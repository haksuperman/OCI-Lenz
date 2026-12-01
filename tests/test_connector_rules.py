"""Common connection rules apply to native anchors, not service names or PNGs."""
import copy
import unittest
import xml.etree.ElementTree as E
from oci_lenz.connector_rules import guides,alignment_issues,VERSION
from oci_lenz.routing import route_native_edges,native_paths


class ConnectorRuleTests(unittest.TestCase):
    def scene(self):
        return {'items':{'n0':{'container':False,'kind':'lb'},
                         'n1':{'container':True,'kind':'backend_set'},
                         'n2':{'container':False,'kind':'compute','parent':'n1'}},
                'edges':[{'id':'e0','source':'n0','target':'n1','kind':'backend'}]}

    def test_single_content_container_uses_its_child_glyph_axis_not_box_midpoint(self):
        request=self.scene();offsets={'n0':26,'n2':26}
        rules=guides(request,offsets)
        self.assertEqual(len(rules),1)
        good={'placements':[{'id':'n0','x':0,'y':100,'width':170,'height':120},
                            {'id':'n1','x':250,'y':40,'width':220,'height':180},
                            {'id':'n2','x':270,'y':100,'width':170,'height':80}]}
        self.assertEqual(alignment_issues(rules,good),[])
        bad=copy.deepcopy(good);bad['placements'][0]['y']-=32
        self.assertTrue(alignment_issues(rules,bad))

    def test_external_vpn_container_does_not_force_a_glyph_row(self):
        request=self.scene()
        request['items']['n0']['kind']='cpe';request['items']['n1']['kind']='ipsec'
        request['items']['n2']['kind']='ipsec_tunnel';request['edges'][0]['kind']='cpe_id'
        self.assertEqual(guides(request,{'n0':24,'n2':None}),[])

    def test_multiple_children_or_mapping_targets_do_not_imply_a_single_child_link(self):
        request=self.scene();request['items']['n3']={**request['items']['n2']}
        self.assertEqual(guides(request,{'n0':26,'n2':26,'n3':26}),[])
        request=self.scene();request['items']['n3']={**request['items']['n1']}
        request['edges'].append({'id':'e1','source':'n0','target':'n3','kind':'backend'})
        self.assertEqual(guides(request,{'n0':26,'n2':26}),[])

    def native(self,kind='cross_connect_group',blocked=False):
        root=E.Element('root')
        for key,x,y,w,h,style in [('left',20,100,100,60,''),
                ('box',300,40,240,200,'verticalAlign=top;align=left;spacing=12;fontSize=12;')]:
            c=E.SubElement(root,'mxCell',id=key,vertex='1',parent='1',value='Container' if key=='box' else '',style=style)
            E.SubElement(c,'mxGeometry',x=str(x),y=str(y),width=str(w),height=str(h))
        if blocked:
            c=E.SubElement(root,'mxCell',id='obstacle',vertex='1',parent='1')
            E.SubElement(c,'mxGeometry',x='180',y='110',width='50',height='40')
        c=E.SubElement(root,'mxCell',id='edge',edge='1',source='left',target='box',parent='1',style='endArrow=block;')
        E.SubElement(c,'mxGeometry',relative='1')
        nodes={'left':{'kind':'virtual_circuit'},'box':{'kind':kind}}
        if blocked:nodes['obstacle']={'kind':'compute'}
        return root,nodes

    def test_container_side_port_matches_source_height_instead_of_box_center(self):
        for kind in ('cross_connect_group','ipsec','vcn'):
            with self.subTest(kind=kind):
                root,nodes=self.native(kind);route_native_edges(root,nodes)
                points=native_paths(root,nodes)[0]['points']
                self.assertTrue(all(abs(p[1]-points[0][1])<1e-6 for p in points))

    def test_straight_feasible_route_discards_old_unnecessary_bends(self):
        root,nodes=self.native()
        g=root.find("mxCell[@id='edge']/mxGeometry")
        a=E.SubElement(g,'Array',**{'as':'points'})
        for x,y in ((140,130),(140,100),(280,100),(280,130)):
            E.SubElement(a,'mxPoint',x=str(x),y=str(y))
        route_native_edges(root,nodes)
        points=native_paths(root,nodes)[0]['points']
        self.assertEqual(len(points),2)

    def test_real_obstacle_retains_needed_orthogonal_turns(self):
        root,nodes=self.native(blocked=True);route_native_edges(root,nodes)
        self.assertGreater(len(native_paths(root,nodes)[0]['points']),2)

    def test_external_fastconnect_plan_needs_no_row_repair(self):
        from unittest.mock import patch
        from oci_lenz.model import sample
        from oci_lenz.display import prepare_display
        from oci_lenz.architecture import make_scene,seed_plan,check_plan
        from oci_lenz.ai import design
        scene=make_scene(prepare_display(sample('fastconnect')),view='overview')
        original=seed_plan(scene)
        self.assertEqual(scene['request']['connector_guides'],[])
        with patch('oci_lenz.ai.request_json',return_value=original) as request:
            result=design(scene,[])
        self.assertEqual(request.call_count,1)
        self.assertEqual(result['connector_rule_version'],VERSION)
        self.assertEqual(check_plan(scene,result),[])

    def test_drg_vcn_fanout_does_not_align_independent_vcns(self):
        from oci_lenz.connector_rules import readability_groups
        request={'items':{'a':{'kind':'drg'},'b':{'kind':'vcn'},'c':{'kind':'vcn'}},
                 'edges':[{'source':'a','target':k,'kind':'drg_network'} for k in ('b','c')]}
        groups=readability_groups(request)
        self.assertEqual(groups['fanouts'],[])
        self.assertEqual(len(groups['corridors']),2)

    def test_assessment_partitions_actual_network_bends_from_internal_flows(self):
        import math
        from oci_lenz.model import sample
        from oci_lenz.display import prepare_display
        from oci_lenz.architecture import make_scene,seed_plan,apply_design
        from oci_lenz.diagram_model import diagram_graph
        from oci_lenz.quality import assess
        from oci_lenz.connector_rules import external_network
        snapshot=prepare_display(sample('fastconnect'));scene=make_scene(snapshot,view='overview')
        plan={'version':3,'overview':seed_plan(scene)}
        xml=apply_design(snapshot,plan);root=E.fromstring(xml).find('diagram/mxGraphModel/root')
        nodes,_=diagram_graph(snapshot);expected=external=0
        for path in native_paths(root,nodes):
            directions=['v' if abs(a[0]-b[0])<1e-6 else 'h'
                        for a,b in zip(path['points'],path['points'][1:]) if math.dist(a,b)>1e-6]
            turns=sum(a!=b for a,b in zip(directions,directions[1:]))
            if external_network(path,nodes):external+=turns
            else:expected+=turns
        metrics=assess(snapshot,plan,xml=xml,scene=scene)['metrics']
        self.assertGreater(external,0)
        self.assertEqual(metrics['internal_edge_bends'],expected)
        self.assertEqual(metrics['edge_bends'],expected+external)

    def test_known_network_endpoint_also_covers_unknown_peer_without_exempting_lb(self):
        from oci_lenz.connector_rules import external_network
        nodes={'a':{'kind':'rpc'},'b':{'kind':'unknown'},'c':{'kind':'backend_set'}}
        self.assertTrue(external_network({'source':'a','target':'b'},nodes))
        self.assertFalse(external_network({'source':'c','target':'b'},nodes))
