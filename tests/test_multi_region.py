"""Explicit regional collection and native geography, without live OCI calls."""
import copy,io,json,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from contextlib import redirect_stdout,redirect_stderr
import xml.etree.ElementTree as E
from oci_lenz.model import sample,graph
from oci_lenz.cli import main
from oci_lenz.draw import render,validate
from oci_lenz.display import prepare_display
from oci_lenz.architecture import make_scene,seed_plan,check_plan

REGIONS=('ap-seoul-1','ap-tokyo-1')


def regional(region,prefix,scenario='basic'):
    s=sample(scenario);ids={r['id']:prefix+r['id'] for r in s['resources']}
    def remap(v):
        if isinstance(v,dict):return {k:(x if k=='kind' else remap(x)) for k,x in v.items()}
        if isinstance(v,list):return [remap(x) for x in v]
        return ids.get(v,v) if isinstance(v,str) else v
    s['resources']=remap(s['resources']);s['scope']['region']=region
    for r in s['resources']:
        r['compartment_id']='synthetic-compartment';r['name']='Synthetic '+prefix+r['name']
    s['scope']['compartments']=['synthetic-compartment'];s['scope']['compartment_names']={'synthetic-compartment':'Synthetic Shared Compartment'}
    for c in s['coverage']:c['region']=region;c['compartment']='synthetic-compartment'
    return s


def multi(scenario='basic'):
    from oci_lenz.inventory_scope import merge
    return merge([regional(r,p,scenario) for r,p in zip(REGIONS,('seoul-','tokyo-'))],REGIONS,['synthetic-compartment'])


class MultiRegionTests(unittest.TestCase):
    def test_cli_repeated_regions_collects_exact_cartesian_scope_and_deduplicates_flags(self):
        calls=[]
        def fetch(profile,region,compartment,config):
            calls.append((profile,region,compartment,config));s=regional(region,region+'-'+compartment+'-')
            s['scope']['compartments']=[compartment];s['scope']['compartment_names']={compartment:'Synthetic '+compartment}
            for r in s['resources']:r['compartment_id']=compartment
            for c in s['coverage']:c['compartment']=compartment
            return s
        with tempfile.TemporaryDirectory() as tmp:
            argv=['oci-lenz','collect','--profile','TEST','--region',REGIONS[0],'--region',REGIONS[1],
                  '--region',REGIONS[0],'--compartment-id','a','--compartment-id','b','--compartment-id','a','--output',tmp]
            with patch.object(sys,'argv',argv),patch('oci_lenz.collect.collect',side_effect=fetch):main()
            s=json.loads((Path(tmp)/'snapshot.json').read_text())
        self.assertEqual(calls,[('TEST',r,c,None) for r in REGIONS for c in ('a','b')])
        self.assertEqual(s['scope']['regions'],list(REGIONS));self.assertNotIn('region',s['scope'])
        self.assertEqual({r['region'] for r in s['resources']},set(REGIONS))
        self.assertEqual({c['region'] for c in s['coverage']},set(REGIONS))
        safe=prepare_display(s);xml=render(safe);validate(xml,safe)
        root=E.fromstring(xml).find('diagram/mxGraphModel/root')
        self.assertEqual(len([c for c in root if c.get('id','').startswith('layout-compartment-')]),4)

    def test_single_region_merge_keeps_legacy_snapshot_scope(self):
        from oci_lenz.inventory_scope import merge
        s=regional(REGIONS[0],'one-');before=copy.deepcopy(s)
        result=merge([s],[REGIONS[0]],['synthetic-compartment'])
        self.assertEqual(result['scope']['region'],REGIONS[0]);self.assertNotIn('regions',result['scope'])
        self.assertEqual(s,before)

    def test_same_resource_id_cannot_be_silently_assigned_to_two_regions(self):
        from oci_lenz.inventory_scope import merge
        a=regional(REGIONS[0],'same-');b=regional(REGIONS[1],'same-')
        with self.assertRaisesRegex(ValueError,'multiple regions'):merge([a,b],REGIONS,['synthetic-compartment'])

    def test_identical_global_edge_waf_is_rendered_once_outside_regional_frames(self):
        from oci_lenz.inventory_scope import merge
        a=regional(REGIONS[0],'a-')
        b=regional(REGIONS[1],'b-')
        policy=dict(id='shared-edge-waf',kind='edge_waf',name='Synthetic Edge WAF',
                    compartment_id='synthetic-compartment',origins=[],origin_status='not_configured')
        for snapshot in (a,b):
            snapshot['resources'].append(copy.deepcopy(policy))
        result=merge([b,a],REGIONS,['synthetic-compartment'])
        observed=[r for r in result['resources'] if r['id']==policy['id']]
        self.assertEqual(observed,[dict(policy,observed_regions=list(REGIONS))])
        self.assertEqual(len(result['coverage']),len(a['coverage'])+len(b['coverage']))
        safe=prepare_display(result)
        xml=render(safe)
        self.assertTrue(validate(xml,safe))
        cell=E.fromstring(xml).find(".//mxCell[@id='shared-edge-waf']")
        self.assertEqual(cell.get('parent'),'1')
        b['resources'][-1]['name']='Conflicting Synthetic Edge WAF'
        with self.assertRaisesRegex(ValueError,'multiple regions'):
            merge([a,b],REGIONS,['synthetic-compartment'])

    def test_single_canvas_keeps_same_compartment_in_distinct_regional_frames(self):
        s=prepare_display(multi());xml=render(s);validate(xml,s)
        root=E.fromstring(xml).find('diagram/mxGraphModel/root');cells={c.get('id'):c for c in root}
        self.assertEqual(len(root.findall("mxCell[@ociCollectedRegion='1']")),2)
        def ancestors(key):
            result=[]
            while key in cells:result.append(key);key=cells[key].get('parent')
            return result
        for prefix,region in zip(('seoul-','tokyo-'),REGIONS):
            frames=[cells[k] for k in ancestors(prefix+'compute') if cells[k].get('ociCollectedRegion')=='1']
            self.assertEqual([c.get('ociRegionName') for c in frames],[region])
        self.assertNotEqual(cells['seoul-vcn'].get('parent'),cells['tokyo-vcn'].get('parent'))
        self.assertEqual(xml,render(s))
        nodes,edges=graph(s)
        for e in edges:
            if e['kind']=='backend':self.assertEqual(nodes[e['source']]['region'],nodes[e['target']]['region'])

    def test_observed_cross_region_rpc_joins_real_endpoints_without_fake_foreign_frame(self):
        s=multi()
        for region,prefix,peer_region,peer in [(REGIONS[0],'seoul-',REGIONS[1],'tokyo-rpc'),(REGIONS[1],'tokyo-',REGIONS[0],'seoul-rpc')]:
            s['resources']+= [dict(id=prefix+'drg',kind='drg',name='Synthetic DRG',region=region),
                             dict(id=prefix+'rpc',kind='rpc',name='Synthetic RPC',region=region,drg_id=prefix+'drg',peer_id=peer,peer_region_name=peer_region)]
        s=prepare_display(s);xml=render(s);validate(xml,s);root=E.fromstring(xml).find('diagram/mxGraphModel/root')
        self.assertFalse(root.findall("mxCell[@ociExternalRegion='1']"))
        peer=root.find("mxCell[@source='seoul-rpc'][@target='tokyo-rpc']")
        self.assertIsNotNone(peer);self.assertEqual(peer.get('parent'),'1')
        scene=make_scene(s,view='overview');self.assertFalse(check_plan(scene,seed_plan(scene)))

    def test_out_of_scope_rpc_region_remains_reference_without_discovery(self):
        s=multi();s['resources'].append(dict(id='outside-rpc',kind='rpc',name='Synthetic RPC',region=REGIONS[0],peer_id='uncollected-peer',peer_region_name='us-ashburn-1'))
        xml=render(prepare_display(s));validate(xml,prepare_display(s))
        self.assertEqual(len(E.fromstring(xml).findall(".//mxCell[@ociExternalRegion='1']")),1)

    def test_regional_vpn_parents_detail_pages_redaction_and_replay(self):
        s=prepare_display(multi('fastconnect'));xml=render(s,detail_pages=True);validate(xml,s)
        scene=make_scene(s,view='overview');plan={'version':3,'overview':seed_plan(scene)}
        self.assertFalse(check_plan(scene,plan['overview']));self.assertEqual(render(s,plan),render(s,plan))
        redacted=prepare_display(multi('fastconnect'),redact=True);validate(render(redacted),redacted)
        self.assertNotIn('Synthetic seoul-',render(redacted))

    def test_wrong_region_parent_is_rejected(self):
        s=prepare_display(multi());doc=E.fromstring(render(s));root=doc.find('diagram/mxGraphModel/root')
        root.find("mxCell[@id='seoul-vcn']").set('parent',root.find("mxCell[@id='tokyo-vcn']").get('parent'))
        with self.assertRaises(ValueError):validate(E.tostring(doc,encoding='unicode'),s)

    def test_empty_and_failed_regions_remain_distinguishable_in_coverage(self):
        from oci_lenz.inventory_scope import merge
        a=regional(REGIONS[0],'a-');a['resources']=[];a['coverage']=[dict(region=REGIONS[0],compartment='synthetic-compartment',service='compute',status='ok',count=0)]
        b=regional(REGIONS[1],'b-');b['resources']=[];b['coverage']=[dict(region=REGIONS[1],compartment='synthetic-compartment',service='compute',status='failed')]
        s=merge([a,b],REGIONS,['synthetic-compartment']);safe=prepare_display(s);xml=render(safe);validate(xml,safe)
        self.assertEqual([c['status'] for c in s['coverage']],['ok','failed'])
        self.assertEqual(len(E.fromstring(xml).findall(".//mxCell[@ociCollectedRegion='1']")),2)

    def test_explicit_user_group_can_span_regions_without_changing_geography(self):
        s=multi();s['presentation']={'groups':[{'label':'Synthetic Shared Service','vcn_ids':['seoul-vcn','tokyo-vcn']}]}
        s=prepare_display(s);xml=render(s);validate(xml,s)
        root=E.fromstring(xml).find('diagram/mxGraphModel/root');cells={c.get('id'):c for c in root}
        for prefix,region in zip(('seoul-','tokyo-'),REGIONS):
            panel=cells[cells[prefix+'vcn'].get('parent')]
            self.assertEqual(panel.get('value'),'Synthetic Shared Service')
            self.assertEqual(cells[panel.get('parent')].get('ociRegionName'),region)

    def test_shared_unresolved_endpoint_does_not_invent_regional_ownership(self):
        s=multi()
        for region,prefix in zip(REGIONS,('seoul-','tokyo-')):
            s['resources'].append(dict(id=prefix+'lpg',kind='lpg',name='Synthetic LPG',region=region,vcn_id=prefix+'vcn',peer_id='missing-shared-peer'))
        s=prepare_display(s);xml=render(s);validate(xml,s)
        c=E.fromstring(xml).find(".//mxCell[@id='unknown:missing-shared-peer']")
        self.assertEqual(c.get('parent'),'1')

    def test_uncollected_peer_in_selected_region_uses_that_region_without_duplicate_frame(self):
        s=multi();s['resources'].append(dict(id='seoul-rpc',kind='rpc',name='Synthetic RPC',region=REGIONS[0],peer_id='missing-tokyo-peer',peer_region_name=REGIONS[1]))
        s=prepare_display(s);xml=render(s);validate(xml,s);root=E.fromstring(xml).find('diagram/mxGraphModel/root')
        self.assertFalse(root.findall("mxCell[@ociExternalRegion='1']"))
        cells={c.get('id'):c for c in root};c=cells['unknown:missing-tokyo-peer']
        self.assertEqual(cells[c.get('parent')].get('ociRegionName'),REGIONS[1])

    def test_missing_selected_region_or_conflicting_resource_scope_is_rejected(self):
        from oci_lenz.inventory_scope import merge
        a=regional(REGIONS[0],'a-')
        with self.assertRaisesRegex(ValueError,'missing regional'):merge([a],REGIONS,['synthetic-compartment'])
        a['resources'][0]['region']=REGIONS[1]
        with self.assertRaisesRegex(ValueError,'conflicts'):merge([a],[REGIONS[0]],['synthetic-compartment'])

    def test_multi_region_merge_is_independent_of_sdk_resource_order(self):
        from oci_lenz.inventory_scope import merge
        source=[regional(r,p) for r,p in zip(REGIONS,('a-','b-'))]
        first=merge(source,REGIONS,['synthetic-compartment'])
        for s in source:s['resources'].reverse()
        second=merge(source,REGIONS,['synthetic-compartment'])
        self.assertEqual(first,second)
