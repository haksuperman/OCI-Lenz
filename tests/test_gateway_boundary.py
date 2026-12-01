"""VCN boundary symbols keep evidence ownership and strict overflow bounds."""
import copy,unittest,xml.etree.ElementTree as E
from oci_lenz.model import sample,graph
from oci_lenz.display import prepare_display
from oci_lenz.architecture import make_scene,seed_plan,check_plan
from oci_lenz.draw import render,validate

class GatewayBoundaryTests(unittest.TestCase):
    def fixture(self):
        s=prepare_display(sample());scene=make_scene(s,view='overview');p=seed_plan(scene)
        return s,scene,p,{b['id']:b for b in p['placements']}

    def test_seed_places_all_gateway_centers_on_right_edge_without_changing_parent(self):
        s,scene,p,b=self.fixture();before=copy.deepcopy(graph(s));self.assertFalse(check_plan(scene,p))
        g=scene['request']['gateway_groups'][0];v=b[g['vcn']]
        for k in g['members']:
            self.assertEqual(scene['items'][k].get('boundary_side'),'right')
            self.assertAlmostEqual(b[k]['x']+b[k]['width']/2,v['x']+v['width'])
            self.assertGreater(b[k]['x']+b[k]['width'],v['x']+v['width'])
        self.assertEqual(graph(s),before)

    def test_render_keeps_native_vcn_parent_and_masks_border_under_glyph(self):
        s,scene,p,b=self.fixture();xml=render(s,{'version':3,'overview':p});validate(xml,s)
        root=E.fromstring(xml).find('diagram/mxGraphModel/root');v=root.find("mxCell[@id='vcn']/mxGeometry")
        for key in ('internet','nat','service'):
            cell=root.find("mxCell[@id='"+key+"']");self.assertEqual(cell.get('parent'),'vcn');self.assertEqual(cell.get('ociGatewayBoundary'),'right')
            g=cell.find('mxGeometry');self.assertAlmostEqual(float(g.get('x'))+float(g.get('width'))/2,float(v.get('width')))
            plate=root.find("mxCell[@id='"+key+"-i-vcn-backplate']");self.assertIsNotNone(plate)
            self.assertEqual(plate.get('parent'),'vcn');self.assertLess(list(root).index(plate),list(root).index(cell))
        self.assertEqual(xml,render(s,{'version':3,'overview':p}))

    def test_inside_gateway_and_unrelated_outside_resource_are_rejected(self):
        s,scene,p,b=self.fixture();b[scene['aliases']['nat']]['x']-=30
        self.assertTrue(check_plan(scene,p))
        s,scene,p,b=self.fixture();key=scene['aliases']['compute'];b[key]['x']=-10
        self.assertTrue(check_plan(scene,p))

    def test_compartment_must_reserve_external_half_of_gateway_cards(self):
        s,scene,p,b=self.fixture();v=scene['aliases']['vcn'];comp=scene['items'][v]['parent']
        b[comp]['width']=b[v]['x']+b[v]['width']-b[comp]['x']+12
        self.assertTrue(any(i.startswith('outside parent') for i in check_plan(scene,p)))

    def test_native_tampering_cannot_turn_an_inside_resource_into_boundary_exception(self):
        s,scene,p,b=self.fixture();doc=E.fromstring(render(s,{'version':3,'overview':p}));root=doc.find('diagram/mxGraphModel/root')
        c=root.find("mxCell[@id='compute']");c.set('ociGatewayBoundary','right');c.find('mxGeometry').set('x','9999')
        with self.assertRaises(ValueError):validate(E.tostring(doc,encoding='unicode'),s)

    def test_multiple_vcns_and_detail_pages_keep_all_gateway_overflow_inside_scope(self):
        s=prepare_display(sample('overview'));xml=render(s,detail_pages=True);validate(xml,s)
        self.assertEqual(len(E.fromstring(xml).findall("diagram[@id='region']//mxCell[@ociGatewayBoundary='right']")),9)

    def test_group_must_stay_near_bottom_and_native_marker_cannot_allow_nan(self):
        s,scene,p,b=self.fixture();group=scene['request']['gateway_groups'][0]
        for k in group['members']:b[k]['y']-=50
        self.assertTrue(any(i.startswith('gateway cluster') for i in check_plan(scene,p)))
        s,scene,p,b=self.fixture();doc=E.fromstring(render(s,{'version':3,'overview':p}))
        c=doc.find("diagram/mxGraphModel/root/mxCell[@id='nat']/mxGeometry");c.set('x','nan')
        with self.assertRaises(ValueError):validate(E.tostring(doc,encoding='unicode'),s)
