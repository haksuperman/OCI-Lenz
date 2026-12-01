"""Remote region references decorate evidence, never discover foreign resources."""
import copy,json,unittest,xml.etree.ElementTree as E
from oci_lenz.model import sample,graph
from oci_lenz.diagram_model import diagram_graph
from oci_lenz.display import prepare_display
from oci_lenz.architecture import make_scene,seed_plan,check_plan
from oci_lenz.draw import render,validate

class RemoteRegionTests(unittest.TestCase):
    def snapshot(self):
        s=sample();s['scope']['region']='ap-seoul-1'
        s['resources'].extend([{'id':'synthetic-drg','kind':'drg','name':'Synthetic DRG'},
            {'id':'synthetic-rpc','kind':'rpc','name':'Synthetic RPC','drg_id':'synthetic-drg','peer_id':'synthetic-foreign-rpc','peer_region_name':'ap-tokyo-1','peering_status':'PEERED'}])
        return s

    def test_projection_preserves_canonical_graph_and_groups_only_evidenced_peers(self):
        s=self.snapshot();before=copy.deepcopy(s);canonical=graph(s);nodes,edges=diagram_graph(s)
        regions=[r for r in nodes.values() if r['kind']=='remote_region'];self.assertEqual(len(regions),1)
        peer=nodes['unknown:synthetic-foreign-rpc'];self.assertEqual(peer['kind'],'remote_peer')
        self.assertEqual(peer['remote_region_id'],regions[0]['id']);self.assertEqual(regions[0]['region_name'],'ap-tokyo-1')
        self.assertEqual(edges,canonical[1]);self.assertEqual(s,before);self.assertEqual(graph(s),canonical)

    def test_same_region_shared_box_distinct_targets_and_conflict_fallback(self):
        s=self.snapshot();r=copy.deepcopy(s['resources'][-1]);r.update(id='synthetic-rpc-2',peer_id='synthetic-foreign-rpc-2');s['resources'].append(r)
        nodes,_=diagram_graph(s);self.assertEqual(sum(r['kind']=='remote_region' for r in nodes.values()),1)
        self.assertEqual(sum(r['kind']=='remote_peer' for r in nodes.values()),2)
        r['peer_id']='synthetic-foreign-rpc';r['peer_region_name']='us-ashburn-1'
        nodes,_=diagram_graph(s);self.assertEqual(nodes['unknown:synthetic-foreign-rpc']['kind'],'unknown')

    def test_missing_same_invalid_region_and_lpg_are_unchanged(self):
        for region in (None,'ap-seoul-1','bad\nregion'):
            s=self.snapshot();s['resources'][-1]['peer_region_name']=region
            nodes,_=diagram_graph(s);self.assertFalse(any(r['kind']=='remote_region' for r in nodes.values()))
        s=self.snapshot();s['resources'][-1]['kind']='lpg';nodes,_=diagram_graph(s)
        self.assertFalse(any(r['kind']=='remote_region' for r in nodes.values()))

    def test_observed_peer_is_not_duplicated_and_missing_id_stays_reference_only(self):
        s=self.snapshot();s['resources'].append({'id':'synthetic-foreign-rpc','kind':'rpc','name':'Observed RPC'})
        nodes,_=diagram_graph(s);self.assertFalse(any(r['kind']=='remote_region' for r in nodes.values()))
        s=self.snapshot();s['resources'][-1].pop('peer_id');nodes,_=diagram_graph(s)
        self.assertEqual(sum(r['kind']=='remote_peer' for r in nodes.values()),1)
        self.assertFalse(any(r['kind']=='vcn' and r['id']!='vcn' for r in nodes.values()))

    def test_native_external_frame_and_endpoint_validate_replay_and_privacy(self):
        s=prepare_display(self.snapshot());scene=make_scene(s,view='overview');p={'version':3,'overview':seed_plan(scene)}
        self.assertFalse(check_plan(scene,p['overview']));xml=render(s,p);validate(xml,s)
        root=E.fromstring(xml).find('diagram/mxGraphModel/root');frame=root.find("mxCell[@ociExternalRegion='1']")
        self.assertIsNotNone(frame);self.assertEqual(frame.get('parent'),'1');self.assertIn('ap-tokyo-1',frame.get('value'))
        self.assertIn('fillColor=#F7F6F3;',frame.get('style'));self.assertIn('strokeColor=#C8C5C0;',frame.get('style'))
        peer=root.find("mxCell[@id='unknown:synthetic-foreign-rpc']");self.assertEqual(peer.get('parent'),frame.get('id'))
        self.assertIn('Remote Peering',peer.get('value'));self.assertNotIn('대상 미확인',peer.get('value'))
        wire=root.find("mxCell[@ociRelationKind='peer_id']");self.assertIn('dashed=1',wire.get('style'))
        self.assertEqual(render(s,p),xml);self.assertNotIn('synthetic-foreign-rpc',json.dumps(scene['request']))
        with self.assertRaises(ValueError):validate(E.tostring(E.fromstring(xml),encoding='unicode').replace('parent="'+frame.get('id')+'"','parent="layout-region"'),s)

    def test_optional_detail_pages_and_no_evidence_keep_existing_layout_signature(self):
        s=prepare_display(self.snapshot());validate(render(s,detail_pages=True),s)
        s=self.snapshot();s['resources'][-1]['peer_region_name']=None
        a=make_scene(prepare_display(s),view='overview');s['resources'][-1].pop('peer_region_name')
        b=make_scene(prepare_display(s),view='overview');self.assertEqual(a['signature'],b['signature'])

    def test_unrelated_reference_does_not_become_foreign_rpc(self):
        s=self.snapshot();s['resources'].append({'id':'synthetic-lpg','kind':'lpg','name':'Synthetic LPG','peer_id':'synthetic-foreign-rpc'})
        nodes,_=diagram_graph(s);self.assertEqual(nodes['unknown:synthetic-foreign-rpc']['kind'],'unknown')

    def test_multiple_regions_are_siblings_and_footer_clears_all_frames(self):
        s=self.snapshot();r=copy.deepcopy(s['resources'][-1]);r.update(id='synthetic-rpc-2',peer_id='synthetic-foreign-2',peer_region_name='us-ashburn-1');s['resources'].append(r)
        s=prepare_display(s);xml=render(s);validate(xml,s);root=E.fromstring(xml).find('diagram/mxGraphModel/root')
        frames=root.findall("mxCell[@ociExternalRegion='1']");self.assertEqual(len(frames),2)
        self.assertTrue(all(c.get('parent')=='1' for c in frames))
        from oci_lenz.remote_regions import frame_bounds
        x,y,w,h=frame_bounds(root);footer=root.find("mxCell[@id='generation-notice']/mxGeometry")
        self.assertGreaterEqual(float(footer.get('y')),y+h+16)
        with self.assertRaises(ValueError):validate(E.tostring(E.fromstring(xml),encoding='unicode').replace('ociExternalRegion="1"','ociExternalRegion="0"',1),s)

    def test_new_region_evidence_invalidates_stale_layout_and_redaction_keeps_semantics(self):
        s=prepare_display(self.snapshot());scene=make_scene(s,view='overview');p={'version':3,'overview':seed_plan(scene)}
        s['resources'][-1]['peer_region_name']='us-ashburn-1'
        with self.assertRaisesRegex(ValueError,'different inventory'):render(s,p)
        redacted=prepare_display(self.snapshot(),redact=True);xml=render(redacted);validate(xml,redacted)
        self.assertIn('Remote Peering 연결 대상',xml);self.assertNotIn('Synthetic RPC',xml)

    def test_heading_stays_above_an_external_region_placed_above_local_region(self):
        s=prepare_display(self.snapshot());scene=make_scene(s,view='overview');plan=seed_plan(scene)
        external=next(k for k,item in scene['items'].items() if item.get('external_reference'))
        members=[k for k,item in scene['items'].items() if item['parent']==external]
        for p in plan['placements']:
            if p['id'] in [external,*members]:p['y']-=60
        root=E.fromstring(render(s,{'version':3,'overview':plan})).find('diagram/mxGraphModel/root')
        notice=root.find("mxCell[@id='notice']/mxGeometry")
        from oci_lenz.remote_regions import frame_bounds
        self.assertLessEqual(float(notice.get('y'))+float(notice.get('height')),frame_bounds(root)[1]-16)
