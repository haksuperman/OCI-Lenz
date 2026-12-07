import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

from oci_lenz import cli
from oci_lenz.model import sample


def edge(root, source, target, kind):
    return next(c for c in root.findall('mxCell[@edge="1"]')
                if (c.get('source'), c.get('target'), c.get('ociRelationKind')) == (source, target, kind))


def visible(cell):
    return cell.get('visible') != '0' and 'opacity=0;' not in cell.get('style', '')


class StandardOverviewTests(unittest.TestCase):
    def draw(self, snapshot, *extra):
        with TemporaryDirectory() as directory:
            path = Path(directory)
            source = path / 'snapshot.json'
            source.write_text(json.dumps(snapshot))
            output = path / 'output'
            with patch('sys.argv', ['oci-lenz', 'draw', '--snapshot', str(source),
                                    '--output', str(output), '--no-ai', '--no-png', *extra]):
                cli.main()
            return [ET.parse(file).getroot() for file in sorted(output.rglob('*.drawio'))]

    def test_backend_display_threshold_is_per_owner(self):
        snapshot = sample()
        resources = snapshot['resources']
        resources.append({'id': 'dense', 'kind': 'nlb', 'name': 'Synthetic NLB', 'subnet_id': 'public'})
        for owner, prefix, count in [('lb', 'sparse', 2), ('dense', 'dense', 4)]:
            for i in range(count):
                resources.append({'id': f'{prefix}-{i}', 'kind': 'backend_set', 'name': f'{prefix}-{i}',
                                  'lb_id': owner, 'backends': [{'ip_address': '10.0.1.10', 'port': 8080}]})
        doc, = self.draw(snapshot)
        root = doc.find('diagram/mxGraphModel/root')
        self.assertTrue(visible(edge(root, 'sparse-0', 'compute', 'backend')))
        self.assertFalse(visible(edge(root, 'dense-0', 'compute', 'backend')))
        self.assertTrue(visible(edge(root, 'dense-0', 'dense', 'lb_id')))
        self.assertIn('10.0.1.10', root.find("mxCell[@id='dense-0']").get('value'))
        self.assertNotIn('10.0.1.10', root.find("mxCell[@id='sparse-0']").get('value'))
        redacted, = self.draw(snapshot, '--redact')
        self.assertNotIn('10.0.1.10', ' '.join(c.get('value', '') for c in redacted.iter('mxCell')))

    def test_gateway_and_file_export_projection(self):
        snapshot = sample()
        snapshot['resources'].extend([
            {'id': 'gateway', 'kind': 'api_gateway', 'name': 'Synthetic Gateway', 'subnet_id': 'public'},
            {'id': 'deployment', 'kind': 'api_deployment', 'name': 'Synthetic Deployment', 'api_gateway_id': 'gateway',
             'backends': [{'type': 'HTTP_BACKEND', 'host': '10.0.1.10'}]},
            {'id': 'mount', 'kind': 'mount_target', 'name': 'Synthetic Mount', 'subnet_id': 'private', 'export_set_id': 'exports'},
            {'id': 'files', 'kind': 'file_system', 'name': 'Synthetic Storage'},
            {'id': 'export', 'kind': 'file_export', 'name': 'Export', 'file_system_id': 'files', 'export_set_id': 'exports'},
        ])
        doc, = self.draw(snapshot)
        root = doc.find('diagram/mxGraphModel/root')
        self.assertFalse(visible(edge(root, 'deployment', 'compute', 'api_backend')))
        self.assertIn('Compute', root.find("mxCell[@id='deployment']").get('value'))
        self.assertFalse(visible(root.find("mxCell[@id='export']")))
        owner, child = [root.find(f"mxCell[@id='{key}']/mxGeometry") for key in ('gateway', 'deployment')]
        self.assertLess(float(owner.get('x')), float(child.get('x')))
        self.assertEqual(root.find("mxCell[@id='mount']").get('parent'), 'private')

    def test_per_vcn_outputs_are_isolated(self):
        snapshot = sample('overview')
        docs = self.draw(snapshot, '--per-vcn')
        self.assertEqual(len(docs), 3)
        for doc in docs:
            root = doc.find('diagram/mxGraphModel/root')
            self.assertEqual(len(root.findall("mxCell[@ociToolkitBoundary='vcn']")), 1)

    def test_vpn_uses_connection_box_and_oke_subnet_title_is_inline(self):
        doc, = self.draw(sample('ipsec-vpn'))
        root = doc.find('diagram/mxGraphModel/root')
        self.assertTrue(visible(root.find("mxCell[@id='qa-vpn']")))
        self.assertTrue(visible(edge(root, 'qa-vpn', 'qa-drg', 'drg_id')))
        self.assertTrue(visible(edge(root, 'qa-vpn', 'qa-cpe', 'cpe_id')))
        self.assertFalse(any(visible(cell) for cell in root if cell.get('parent') == 'qa-vpn'
                             and cell.get('id', '').startswith('qa-tunnel')))
        doc, = self.draw(sample('oke'))
        root = doc.find('diagram/mxGraphModel/root')
        subnet = root.find("mxCell[@id='qa-pods']")
        self.assertIn('10.0.4.0/24', subnet.get('value'))
        self.assertIn('OKE Pod Subnet', subnet.get('value'))
        self.assertFalse(any(c.get('value') == 'OKE Pods' for c in root))

    def test_reciprocal_rpc_has_one_wire_between_mirrored_regions(self):
        doc, = self.draw(sample('multi-region'))
        root = doc.find('diagram/mxGraphModel/root')
        peers = [c for c in root if c.get('ociRelationKind') == 'peer_id' and visible(c)]
        self.assertEqual(len(peers), 1)
        self.assertIn('startArrow=open;', peers[0].get('style'))
        self.assertIn('endArrow=open;', peers[0].get('style'))
        self.assertIn('dashed=1;', peers[0].get('style'))
        compartments = [c for c in root if c.get('ociToolkitBoundary') == 'compartment']
        cells = {c.get('id'): c for c in root}
        for prefix, direction in [('seoul', 1), ('tokyo', -1)]:
            drg = cells[prefix + '-drg']
            compartment = next(c for c in compartments if c.get('parent') == drg.get('parent'))
            drg_x, compartment_x = [float(c.find('mxGeometry').get('x')) for c in (drg, compartment)]
            self.assertGreater((drg_x - compartment_x) * direction, 0)

    def test_bucket_par_resolves_without_retaining_token_or_object_path(self):
        from types import SimpleNamespace
        from oci_lenz.application_services import backend_references
        from oci_lenz.regional_services import bucket_fingerprint

        backend = SimpleNamespace(type='HTTP_BACKEND',
            url='https://objectstorage.sample-region-1.oraclecloud.com/p/fake-token/n/namespace/b/example/o/private-object?x=secret')
        refs = backend_references(backend, set())
        fingerprint = bucket_fingerprint('sample-region-1', 'namespace', 'example')
        self.assertEqual(refs[0]['bucket_fingerprint'], fingerprint)
        snapshot = sample('api-gateway')
        deployment = next(r for r in snapshot['resources'] if r['kind'] == 'api_deployment')
        deployment['backends'] = refs
        snapshot['resources'].append({'id': 'example', 'name': 'Synthetic Bucket', 'kind': 'object_storage_bucket',
                                      'bucket_fingerprint': fingerprint})
        doc, = self.draw(snapshot)
        root = doc.find('diagram/mxGraphModel/root')
        self.assertFalse(visible(edge(root, deployment['id'], 'example', 'api_backend')))
        self.assertIn('Bucket · Synthetic Bucket', root.find(f"mxCell[@id='{deployment['id']}']").get('value'))
        data = json.dumps(snapshot) + ET.tostring(doc, encoding='unicode')
        for value in ('fake-token', 'private-object', 'x=secret'):
            self.assertNotIn(value, data)
        backend.url = 'https://objectstorage.sample-region-1.oraclecloud.com.example.com/p/token/n/namespace/b/example/o'
        self.assertNotIn('bucket_fingerprint', backend_references(backend, set())[0])

    def test_saved_legacy_layout_can_replay_without_reinterpreting_geometry(self):
        from oci_lenz.architecture import make_scene, seed_plan
        from oci_lenz.display import prepare_display
        snapshot = sample()
        legacy = {'version': 3, 'overview': seed_plan(make_scene(prepare_display(snapshot)))}
        with TemporaryDirectory() as directory:
            path = Path(directory) / 'layout.json'
            path.write_text(json.dumps(legacy))
            doc, = self.draw(snapshot, '--reuse-layout', str(path))
        self.assertIsNone(doc.find('diagram/mxGraphModel/root').get('ociStandardOverview'))
