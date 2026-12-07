"""Evidence-based diagram projection; the collected inventory remains unchanged."""
import copy
from .model import current_resources, graph


def diagram_resources(snapshot):
    return [r for r in current_resources(snapshot) if r['kind']!='drg_attachment']


def diagram_graph(snapshot):
    raw,canonical=graph(snapshot)
    attachments={k for k,r in raw.items() if r['kind']=='drg_attachment'}
    nodes={k:copy.deepcopy(r) for k,r in raw.items() if k not in attachments}
    edges=[copy.deepcopy(e) for e in canonical if e['source'] not in attachments and e['target'] not in attachments]
    refs={(e['source'],e['kind']):e for e in canonical}
    for key in sorted(attachments):
        r=raw[key];owner=refs.get((key,'drg_id'));network=refs.get((key,'attachment_network'))
        source=owner['target'] if owner else 'unknown:missing-drg:'+key
        target=network['target'] if network else 'unknown:missing-network:'+key
        for endpoint in (source,target):nodes.setdefault(endpoint,{'id':endpoint,'kind':'unknown','name':'대상 미확인'})
        evidence=('DrgAttachment.drg_id' if owner else 'DrgAttachment.drg_id unavailable')+' + '+(network['evidence'] if network else 'DrgAttachment.network_details.id unavailable')
        # A native RPC owner relation already expresses the same endpoint pair.
        existing=next((e for e in edges if {e['source'],e['target']}=={source,target} and e['kind'] in ('drg_id','gateway_id','drg_network')),None)
        if existing is None:
            existing={'source':source,'target':target,'kind':'drg_network','label':'','evidence':evidence,'network_type':r.get('network_type')}
            edges.append(existing)
        elif evidence not in existing['evidence']:existing['evidence']+='; '+evidence
        existing.setdefault('attachment_ids',[]).append(key)
    for e in edges:
        if e.get('attachment_ids'):e['attachment_ids']=sorted(set(e['attachment_ids']))
    # Preserve a readable tunnel chain rather than a redundant ownership triangle.
    via_tunnels={(e['source'],nodes[e['target']].get('ipsec_id')) for e in edges if e['kind']=='drg_network' and nodes[e['target']]['kind']=='ipsec_tunnel'}
    from .standard_overview import enabled
    if enabled(snapshot):
        existing={(e['target'],e['source']) for e in edges if e['kind']=='drg_id' and nodes[e['source']]['kind']=='ipsec'}
        for drg,vpn in sorted((drg,vpn) for drg,vpn in via_tunnels if vpn in nodes and nodes[vpn]['kind']=='ipsec'):
            if (drg,vpn) in existing or nodes[drg]['kind']!='drg':
                continue
            matches=[e for e in edges if e['kind']=='drg_network' and e['source']==drg and nodes[e['target']].get('ipsec_id')==vpn]
            edges.append({'source':vpn,'target':drg,'kind':'drg_id','label':'',
                          'evidence':'DrgAttachment.network_details.id → observed IPSec tunnel → IPSecConnection',
                          'attachment_ids':sorted({a for e in matches for a in e.get('attachment_ids',[])})})
    else:
        edges=[e for e in edges if not (e['kind']=='drg_id' and nodes[e['source']]['kind']=='ipsec' and (e['target'],e['source']) in via_tunnels)]
    # NLB unresolved endpoints are owned registration annotations, not OCI VMs.
    # Canonical targets/evidence remain unchanged; each registration has its own ID.
    from .managed_data import address
    for e in edges:
        if e['kind']!='backend' or nodes[e['target']]['kind']!='unknown':continue
        owner=nodes.get(e['source'],{});lb=nodes.get(owner.get('lb_id'),{})
        if lb.get('kind')!='nlb':continue
        r=nodes[e['target']];ip=address(e.get('registered_ip'))
        hidden=snapshot.get('presentation',{}).get('redacted',False)
        r.update(kind='backend_endpoint',name='등록 백엔드',backend_set_id=e['source'],
                 display_details=[('IP 숨김' if hidden else 'IP: '+ip) if ip else 'IP 미확인'],
                 resolution_status=e.get('resolution_status','not_recorded'))
    # Derived annotation only: canonical resources/endpoints remain untouched.
    for key,r in nodes.items():
        if r['kind']!='backend_set':continue
        r.pop('backend_badge',None)
        if 'overview_note' in r:
            continue
        count=sum(e['source']==key and e['kind']=='backend' and nodes[e['target']]['kind']=='unknown' for e in edges)
        if r.get('backends_status')=='unavailable':r['backend_badge']='백엔드 조회 불가'
        elif count:r['backend_badge']='백엔드 대상 미확인 ('+str(count)+')'
        elif not r.get('backends') and r.get('backends_status')!='ok':r['backend_badge']='백엔드 조회 상태 미확인'
    from .remote_regions import project
    project(snapshot,nodes,edges)
    return nodes,edges
