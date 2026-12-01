"""VPN labels decorate canonical CPE edges without changing tunnel topology."""
import copy
import unittest
import xml.etree.ElementTree as E
from oci_lenz.model import sample
from oci_lenz.display import prepare_display
from oci_lenz.draw import render,validate

class VpnPresentationTests(unittest.TestCase):
    def snapshot(self):return prepare_display(sample('ipsec-vpn'))

    def test_one_native_inline_label_per_vpn_cpe_relation_on_each_page(self):
        s=self.snapshot();before=copy.deepcopy(s);xml=render(s,detail_pages=True);validate(xml,s)
        self.assertEqual(s,before)
        for root in E.fromstring(xml).findall('diagram/mxGraphModel/root'):
            edges=[c for c in root if c.get('edge')=='1' and c.get('visible')!='0' and c.get('ociRelationKind')=='cpe_id']
            labels=[c for c in root if c.get('value')=='Site-to-Site VPN']
            self.assertEqual(len(labels),len(edges))
            for c in edges:
                self.assertEqual(c.get('value'),'Site-to-Site VPN')
                self.assertEqual(c.get('ociVPNLabelProjection'),'1')
                self.assertIn('textOpacity=100;',c.get('style'))
                self.assertIn('labelBackgroundColor=#F7F6F3;',c.get('style'))
                g=c.find('mxGeometry');self.assertEqual((g.get('x'),g.get('y')),('0','0'))
                self.assertIsNone(g.find("mxPoint[@as='offset']"))

    def test_container_is_neutral_without_changing_its_tunnel_children(self):
        s=self.snapshot();root=E.fromstring(render(s)).find('diagram/mxGraphModel/root')
        for r in s['resources']:
            if r['kind']=='ipsec':
                c=root.find("mxCell[@id='%s']"%r['id']);style=c.get('style')
                self.assertIn('fillColor=#F7F6F3;',style);self.assertIn('strokeColor=#697778;',style)
                self.assertNotIn('#F3F8FA',style)
            if r['kind']=='ipsec_tunnel':
                c=root.find("mxCell[@id='%s']"%r['id']);self.assertEqual(c.get('parent'),r['ipsec_id'])
                self.assertNotEqual(c.get('value'),'Site-to-Site VPN')

    def test_label_and_relation_tampering_are_rejected(self):
        s=self.snapshot()
        for field,value in [('value','Invented VPN'),('target','not-a-cpe'),('ociRelationKind','peer_id')]:
            doc=E.fromstring(render(s));c=doc.find(".//mxCell[@ociVPNLabelProjection='1']")
            self.assertIsNotNone(c);c.set(field,value)
            with self.subTest(field=field),self.assertRaises(ValueError):validate(E.tostring(doc,encoding='unicode'),s)

    def test_non_vpn_edge_cannot_claim_vpn_projection(self):
        s=self.snapshot();doc=E.fromstring(render(s));root=doc.find('diagram/mxGraphModel/root')
        c=next(c for c in root if c.get('edge')=='1' and c.get('ociRelationKind')!='cpe_id')
        c.set('ociVPNLabelProjection','1');c.set('value','Site-to-Site VPN')
        with self.assertRaises(ValueError):validate(E.tostring(doc,encoding='unicode'),s)

    def test_absent_cpe_does_not_create_a_label_or_new_edge(self):
        s=self.snapshot()
        for r in s['resources']:
            if r['kind']=='ipsec':r.pop('cpe_id',None)
        xml=render(s);validate(xml,s)
        self.assertFalse(E.fromstring(xml).findall(".//mxCell[@ociVPNLabelProjection='1']"))

    def test_vpn_and_tunnels_use_square_neutral_frames_without_restylizing_backend_sets(self):
        s=self.snapshot();root=E.fromstring(render(s)).find('diagram/mxGraphModel/root')
        for r in s['resources']:
            if r['kind'] not in ('ipsec','ipsec_tunnel','backend_set'):continue
            c=root.find("mxCell[@id='%s']"%r['id'])
            st=dict(p.split('=',1) for p in c.get('style').split(';') if '=' in p)
            if r['kind']=='ipsec':
                self.assertEqual(st['rounded'],'0');self.assertEqual(st['strokeWidth'],'0.8')
                self.assertIn('IPSec VPN',c.get('value'));self.assertIn(r['name'],c.get('value').replace('\n',''))
            elif r['kind']=='ipsec_tunnel':
                self.assertEqual(st['rounded'],'0');self.assertEqual(st['fillColor'],'#FFFFFF')
                self.assertEqual(st['strokeColor'],'#C8C5C0')
            else:self.assertEqual(st['fillColor'],'#F1F5F5')

    def test_new_diagnostic_scene_stacks_tunnels_vertically_inside_vpn(self):
        from oci_lenz.architecture import make_scene,seed_plan,check_plan
        s=self.snapshot();scene=make_scene(s,view='overview');plan=seed_plan(scene)
        boxes={p['id']:p for p in plan['placements']}
        tunnels=[boxes[scene['aliases'][r['id']]] for r in s['resources'] if r['kind']=='ipsec_tunnel']
        self.assertEqual(len(tunnels),2);self.assertEqual(tunnels[0]['x'],tunnels[1]['x'])
        self.assertGreater(abs(tunnels[0]['y']-tunnels[1]['y']),0)
        self.assertFalse(check_plan(scene,plan))

    def test_official_vpn_header_symbol_does_not_add_inventory_or_connector(self):
        from oci_lenz.diagram_model import diagram_graph
        s=self.snapshot();xml=render(s,detail_pages=True);validate(xml,s);nodes,edges=diagram_graph(s)
        for root in E.fromstring(xml).findall('diagram/mxGraphModel/root'):
            cells={c.get('id'):c for c in root}
            for r in s['resources']:
                if r['kind']!='ipsec' or r['id'] not in cells:continue
                key=r['id']+'-i-vpn-header';symbol=cells.get(key+'-icon')
                self.assertIsNotNone(symbol)
                self.assertIn('Library.xml:211',symbol.get('ociOfficialIcon'))
                self.assertEqual(symbol.get('parent'),r['id'])
                self.assertFalse(any(c.get('edge')=='1' for c in root if c.get('id','').startswith(key)))
                g=symbol.find('mxGeometry');self.assertLessEqual(float(g.get('y'))+float(g.get('height')),48)
                self.assertIn('spacingLeft=38;',cells[r['id']].get('style'))
            self.assertTrue(all(c.get('id','').startswith('edge-') for c in root if c.get('edge')=='1'))

    def test_header_icon_clipping_missing_art_and_wrong_owner_are_rejected(self):
        s=self.snapshot()
        for failure in ('clipped','missing','wrong_owner','missing_art'):
            doc=E.fromstring(render(s));root=doc.find('diagram/mxGraphModel/root')
            icon=root.find("mxCell[@ociVPNHeaderIcon='1']")
            if failure=='clipped':icon.find('mxGeometry').set('x','200')
            elif failure=='missing':root.remove(icon)
            elif failure=='wrong_owner':icon.set('parent','qa-cpe')
            else:
                for c in list(root):
                    if c.get('parent')==icon.get('id'):root.remove(c)
            with self.subTest(failure=failure),self.assertRaises(ValueError):validate(E.tostring(doc,encoding='unicode'),s)

    def test_vpn_header_measurement_reserves_symbol_width_for_long_titles(self):
        from oci_lenz.vpn_presentation import header_metrics
        from oci_lenz.typography import header_metrics as ordinary
        text='IPSec VPN / Synthetic VPN connection with a long exact resource name'
        self.assertGreaterEqual(header_metrics(text,220)['header_height'],ordinary(text,220)['header_height'])
        self.assertEqual(header_metrics(text,220),ordinary(text,182))

    def test_fresh_plan_rejects_horizontal_vpn_tunnels_and_keeps_vertical_pair(self):
        from oci_lenz.architecture import make_scene,seed_plan,check_plan
        from oci_lenz.connector_rules import VERSION
        from oci_lenz.vpn_presentation import layout_issues
        scene=make_scene(self.snapshot(),view='overview');plan=seed_plan(scene)
        plan['connector_rule_version']=VERSION
        self.assertFalse(layout_issues(scene,plan))
        boxes={p['id']:p for p in plan['placements']}
        tunnels=[k for k,v in scene['items'].items() if v['kind']=='ipsec_tunnel']
        boxes[tunnels[1]]['x']+=100
        self.assertTrue(any('VPN tunnels must stack vertically' in e for e in check_plan(scene,plan)))
