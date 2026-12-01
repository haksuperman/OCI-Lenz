"""Official LPG symbol must remain a resource icon, not a logical name tag."""
import unittest,xml.etree.ElementTree as E
from oci_lenz.draw import icon,icon_extent,render,validate
from oci_lenz.model import sample
from oci_lenz.display import prepare_display
from oci_lenz.architecture import make_scene

class LpgIconTests(unittest.TestCase):
    def snapshot(self):
        s=sample();s['resources'].append({'id':'synthetic-lpg','kind':'lpg','name':'Synthetic LPG','vcn_id':'vcn','peer_id':'outside-lpg','peering_status':'PEERED'});return prepare_display(s)

    def test_official_architecture_symbol_is_native_and_keeps_footprint(self):
        from oci_lenz.draw import ICONS
        self.assertEqual(ICONS['lpg'],30)
        root=E.Element('root');icon(root,'lpg','lpg',7,9)
        group=root.find("mxCell[@id='lpg-icon']");self.assertIsNotNone(group)
        self.assertIn('Oracle OCI Library.xml:30',group.get('ociOfficialIcon',''))
        self.assertIn('LPG',group.get('ociOfficialIcon',''))
        self.assertFalse(any('image=data:' in c.get('style','') for c in root))
        self.assertGreater(len(root.findall('mxCell')),2)
        self.assertEqual(icon_extent('lpg'),(54,54))
        g=group.find('mxGeometry');self.assertEqual((float(g.get('x')),float(g.get('y'))),(7,9))

    def test_label_is_attached_to_icon_and_vcn_membership_is_preserved(self):
        s=self.snapshot();xml=render(s);validate(xml,s);root=E.fromstring(xml).find('diagram/mxGraphModel/root')
        c=root.find("mxCell[@id='synthetic-lpg']");self.assertEqual(c.get('parent'),'vcn')
        self.assertIn('Synthetic LPG',c.get('value'));self.assertNotIn('fillColor=#F1F5F5',c.get('style'))
        scene=make_scene(s,view='overview');item=scene['items'][scene['aliases']['synthetic-lpg']]
        self.assertEqual(item['representation'],'icon_label');self.assertGreater(item['min_height'],54)
        self.assertNotIn('Synthetic LPG',str(scene['request']))

    def glyph_scene(self,offset=4,obstacle=False):
        root=E.Element('root');nodes={'a':{'kind':'waf'},'b':{'kind':'lb'}}
        for key,x,y in [('a',0,0),('b',300,offset)]:
            c=E.SubElement(root,'mxCell',id=key,parent='1',vertex='1',style='ociNativeLabel=1;ociContentX=58;ociContentY=8;ociContentW=54;ociContentH=82;')
            E.SubElement(c,'mxGeometry',x=str(x),y=str(y),width='170',height='110')
            g=E.SubElement(root,'mxCell',id=key+'-icon',parent=key,vertex='1',style='group')
            E.SubElement(g,'mxGeometry',x='58',y='8',width='54',height='54')
        if obstacle:
            nodes['block']={'kind':'compute'};c=E.SubElement(root,'mxCell',id='block',parent='1',vertex='1',style='')
            E.SubElement(c,'mxGeometry',x='190',y='25',width='30',height='30')
        c=E.SubElement(root,'mxCell',id='edge',source='a',target='b',parent='1',edge='1',style='endArrow=open;',ociRelationKind='waf_protection')
        E.SubElement(c,'mxGeometry',relative='1');return root,nodes

    def test_small_glyph_row_difference_has_no_unnecessary_dogleg(self):
        from oci_lenz.routing import route_native_edges,native_paths
        root,nodes=self.glyph_scene();route_native_edges(root,nodes);points=native_paths(root,nodes)[0]['points']
        self.assertTrue(all(abs(y-points[0][1])<1e-6 for x,y in points))
        self.assertEqual(root.find("mxCell[@id='a']/mxGeometry").get('y'),'0')
        self.assertEqual(root.find("mxCell[@id='b']/mxGeometry").get('y'),'4')

    def test_large_offsets_and_obstacles_are_not_straightened_through_resources(self):
        from oci_lenz.routing import route_native_edges,native_paths,intersects
        for offset,obstacle in [(40,False),(4,True)]:
            root,nodes=self.glyph_scene(offset,obstacle);route_native_edges(root,nodes);p=native_paths(root,nodes)[0]['points']
            self.assertTrue(all(abs(a[0]-b[0])<1e-6 or abs(a[1]-b[1])<1e-6 for a,b in zip(p,p[1:])))
            if obstacle:self.assertFalse(any(intersects(a,b,(190,25,30,30)) for a,b in zip(p,p[1:])))
            else:self.assertGreater(abs(p[0][1]-p[-1][1]),8)

    def test_local_peering_is_one_native_inline_label_for_reciprocal_refs(self):
        s=sample('network-peering');s=prepare_display(s);xml=render(s);validate(xml,s)
        root=E.fromstring(xml).find('diagram/mxGraphModel/root');labels=[c for c in root if c.get('value')=='Local Peering']
        self.assertEqual(len(labels),1);c=labels[0];self.assertEqual(c.get('edge'),'1')
        self.assertIn('textOpacity=100;',c.get('style'));self.assertIn('labelBackgroundColor=',c.get('style'))
        g=c.find('mxGeometry');self.assertEqual(g.get('x'),'0');self.assertEqual(g.get('y'),'0')
        self.assertIsNone(g.find("mxPoint[@as='offset']"))
        self.assertEqual(c.get('ociRelationKind'),'peer_id')
        self.assertNotIn('Local Peering',str(make_scene(s,view='overview')['request']))

    def test_local_label_does_not_change_rpc_or_allow_label_tampering(self):
        s=prepare_display(sample('network-peering'));xml=render(s,detail_pages=True);validate(xml,s)
        doc=E.fromstring(xml)
        for root in doc.findall('diagram/mxGraphModel/root'):
            for c in root:
                if c.get('ociRelationKind')=='peer_id' and c.get('value')=='Local Peering':
                    self.assertEqual(c.get('ociLocalPeeringProjection'),'1')
        label=doc.find(".//mxCell[@ociPeeringLabel='local']");label.set('value','Unverified topology')
        with self.assertRaisesRegex(ValueError,'relationship mismatch'):validate(E.tostring(doc,encoding='unicode'),s)

    def test_membership_edge_cannot_be_relabelled_as_local_peering(self):
        s=prepare_display(sample('network-peering'));doc=E.fromstring(render(s));root=doc.find('diagram/mxGraphModel/root')
        from oci_lenz.diagram_model import diagram_graph
        nodes,_=diagram_graph(s)
        c=next(c for c in root if c.get('edge')=='1' and c.get('ociRelationKind')=='vcn_id' and nodes[c.get('source')]['kind']=='lpg')
        c.set('ociRelationKind','peer_id');c.set('ociLocalPeeringProjection','1');c.set('value','Local Peering');c.set('visible','1')
        with self.assertRaises(ValueError):validate(E.tostring(doc,encoding='unicode'),s)
