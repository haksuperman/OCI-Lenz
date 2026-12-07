"""Explicit region/compartment inventory scope, with legacy single-region support."""
import copy


def regions(snapshot):
    scope=snapshot['scope'];values=scope.get('regions')
    if values is None:values=[scope.get('region')]
    if not isinstance(values,list) or not values or any(not isinstance(v,str) or not v.strip() for v in values):
        raise ValueError('invalid region scope')
    return sorted(set(values))


def merge(snapshots,selected_regions,compartments):
    selected=sorted(set(selected_regions));compartments=list(dict.fromkeys(compartments))
    if not selected or not snapshots:raise ValueError('empty collection scope')
    result={'version':1,'scope':{'compartments':compartments},'resources':[],'coverage':[]};by_id={};owners={};observed=set()
    if len(selected)==1:result['scope']['region']=selected[0]
    else:result['scope']['regions']=selected
    for original in snapshots:
        s=copy.deepcopy(original);region=s['scope']['region']
        if region not in selected:raise ValueError('snapshot outside selected regions')
        observed.add(region)
        result['scope'].setdefault('compartment_names',{}).update(s['scope'].get('compartment_names',{}))
        name=s['scope'].get('tenancy_name')
        if name:
            if result['scope'].get('tenancy_name',name)!=name:raise ValueError('conflicting tenancy metadata')
            result['scope']['tenancy_name']=name
        for r in s['resources']:
            if r.get('region',region)!=region:raise ValueError('resource region conflicts with collection scope')
            key=r['id']
            if key in owners and owners[key]!={region}:
                previous={k:v for k,v in by_id[key].items() if k not in ('region','observed_regions')}
                current={k:v for k,v in r.items() if k!='region'}
                if r['kind']!='edge_waf' or previous!=current:
                    raise ValueError('resource identity observed in multiple regions')
                owners[key].add(region)
                by_id[key]=dict(current,observed_regions=sorted(owners[key]))
                continue
            owners[key]={region}
            if len(selected)>1:r['region']=region
            by_id[key]=r
        result['coverage'].extend(s.get('coverage',[]))
    if observed!=set(selected):raise ValueError('missing regional snapshot')
    result['resources']=[by_id[k] for k in sorted(by_id)] if len(selected)>1 else list(by_id.values())
    return result


def region_frames(snapshot):
    return {region:('layout-region' if i==0 else 'layout-region-'+str(i)) for i,region in enumerate(regions(snapshot))}


def region_owners(snapshot,nodes,edges):
    selected=regions(snapshot);result={};actual={r['id'] for r in snapshot['resources']}
    for key in actual & nodes.keys():
        resource=nodes[key]
        if resource['kind']=='edge_waf' and 'observed_regions' in resource:
            observed=resource['observed_regions']
            if len(set(observed))<2 or not set(observed)<=set(selected) or 'region' in resource:
                raise ValueError('invalid global Edge WAF observation scope')
            result[key]=None
            continue
        region=resource.get('region',selected[0] if len(selected)==1 else None)
        if region not in selected:raise ValueError('resource missing or outside explicit region scope')
        result[key]=region
    # Unknown endpoints get a display anchor only when the entire unknown
    # component has neighbors in one observed region. Shared unknowns stay on
    # the page, without pretending to belong to either region.
    for key,r in nodes.items():
        if key not in actual and r.get('reference_region') in selected:result[key]=r['reference_region']
    anchors=set(result)
    pending=set(nodes)-anchors;neighbors={k:set() for k in nodes}
    for e in edges:
        neighbors[e['source']].add(e['target']);neighbors[e['target']].add(e['source'])
    pending={k for k in pending if nodes[k]['kind'] not in ('remote_region','remote_peer')}
    while pending:
        start=min(pending);component={start};todo=[start];observed=set()
        while todo:
            for key in neighbors[todo.pop()]:
                if key in anchors and result[key] is not None:observed.add(result[key])
                elif key in pending and key not in component:component.add(key);todo.append(key)
        owner=next(iter(observed)) if len(observed)==1 else (selected[0] if len(selected)==1 else None)
        result.update({k:owner for k in component});pending-=component
    return result


def compartment_pairs(snapshot,nodes,keys,owners):
    from .application_services import compartment_resource
    return sorted({(owners[k],nodes[k].get('compartment_id') or 'unspecified') for k in keys
                   if k in nodes and (nodes[k]['kind']=='vcn' or compartment_resource(nodes[k],nodes))})


def vcn_views(snapshot):
    """Build scoped VCN views with observed membership and shared network links."""
    from .model import graph

    membership = {
        'vcn_id', 'subnet_id', 'subnet_ids', 'backup_subnet_id', 'route_table_id',
        'nsg_ids', 'backup_nsg_ids', 'instance_id', 'lb_id', 'api_gateway_id',
        'application_id', 'vm_cluster_id', 'db_system_id', 'vnic_id', 'vnic2_id',
        'backup_vnic_id', 'backup_vnic2_id', 'file_system_id', 'mount_export',
        'attachment_network', 'waf_protection', 'edge_protection',
    }
    outward = {'drg_id', 'cpe_id', 'cross_connect_mapping', 'cross_connect_group_id'}
    shared = {'drg_id': {'ipsec', 'rpc'}, 'ipsec_id': {'ipsec_tunnel'},
              'gateway_id': {'virtual_circuit'}, 'cross_connect_group_id': {'cross_connect'}}
    selected = regions(snapshot)
    for region in selected:
        resources = {}
        for raw in snapshot['resources']:
            if raw.get('region', selected[0] if len(selected) == 1 else None) != region and region not in raw.get('observed_regions', []):
                continue
            resource = {**raw, 'region': region}
            resource.pop('observed_regions', None)
            resources[resource['id']] = resource
        scope = {**snapshot['scope'], 'region': region}
        scope.pop('regions', None)
        regional = {**snapshot, 'scope': scope, 'resources': list(resources.values()),
                    'coverage': [entry for entry in snapshot.get('coverage', []) if entry.get('region') == region]}
        _, edges = graph(regional)
        anchors = {}
        for key, resource in resources.items():
            direct = resource.get('vcn_id') or (key if resource['kind'] == 'vcn' else None)
            subnets = [resource.get('subnet_id'), resource.get('backup_subnet_id'), *resource.get('subnet_ids', [])]
            anchors[key] = ({direct} | {resources.get(subnet, {}).get('vcn_id') for subnet in subnets}) - {None}

        for vcn in sorted((r for r in resources.values() if r['kind'] == 'vcn'), key=lambda r: (r['name'].casefold(), r['id'])):
            key = vcn['id']
            included = {key}
            while True:
                before = len(included)
                for e in edges:
                    source, target, relation = e['source'], e['target'], e['kind']
                    if relation not in membership or source not in resources or target not in resources:
                        continue
                    if source in included and (not anchors[target] or key in anchors[target]):
                        included.add(target)
                    if target in included and (not anchors[source] or key in anchors[source]):
                        included.add(source)
                if len(included) == before:
                    break
            while True:
                before = len(included)
                for e in edges:
                    source, target, relation = e['source'], e['target'], e['kind']
                    if source not in resources or target not in resources:
                        continue
                    if source in included and (relation in outward or
                                               (relation == 'api_backend' and resources[target]['kind'] == 'object_storage_bucket')):
                        included.add(target)
                    if target in included and resources[source]['kind'] in shared.get(relation, ()):
                        included.add(source)
                if len(included) == before:
                    break
            presentation = {**snapshot.get('presentation', {})}
            if 'groups' in presentation:
                presentation['groups'] = [{**g, 'vcn_ids': [key]} for g in presentation['groups'] if key in g['vcn_ids']]
            subset = {**regional, 'scope': {**scope, 'view_vcn_name': vcn['name']},
                      'resources': [resources[k] for k in sorted(included)],
                      'presentation': presentation}
            # Keep ambiguous or out-of-view endpoints from resolving differently
            # when the renderer narrows the observed inventory.
            configured = {'backend', 'api_backend', 'edge_protection'}
            subset['presentation']['observed_endpoint_edges'] = [
                e for e in edges if e['source'] in included and e['kind'] in configured]
            subset['relationships'] = graph(subset)[1]
            yield region, subset
