"""Display-only foreign RPC anchors from local API evidence. No discovery."""
import hashlib
import re


def project(snapshot,nodes,edges):
    from .inventory_scope import regions as scope_regions
    selected=scope_regions(snapshot)
    references={}
    for e in edges:
        source=nodes[e['source']];target=nodes[e['target']]
        if e['kind']!='peer_id' or source['kind']!='rpc' or target['kind']!='unknown':continue
        references.setdefault(e['target'],[]).append(source.get('peer_region_name'))
    for target,regions in sorted(references.items()):
        region=regions[0]
        if not isinstance(region,str) or not re.fullmatch(r'[a-z][a-z0-9]*(?:-[a-z0-9]+){2,}',region):continue
        if any(r!=region for r in regions):continue
        local={nodes[e['source']].get('region',selected[0] if len(selected)==1 else None) for e in edges if e['target']==target}
        if local=={region}:continue
        # A shared generic unknown cannot change meaning for unrelated relations.
        if any(e['target']==target and (e['kind']!='peer_id' or nodes[e['source']]['kind']!='rpc') for e in edges):continue
        if region in selected:
            if len(selected)>1:
                nodes[target].update(name='Remote Peering 연결 대상 (미조회)',reference_region=region,
                                     evidence='RemotePeeringConnection.peer_region_name + peer_id reference')
            continue
        key='remote-region:'+hashlib.sha256(region.encode()).hexdigest()[:16]
        nodes.setdefault(key,{'id':key,'kind':'remote_region','name':'OCI Region / '+region,'region_name':region,
                              'evidence':'RemotePeeringConnection.peer_region_name','display_details':[]})
        nodes[target].update(kind='remote_peer',name='Remote Peering 연결 대상',remote_region_id=key,
                             region_name=region,display_details=[],evidence='RemotePeeringConnection.peer_region_name + peer_id reference')


def frame_bounds(root):
    frames=[c.find('mxGeometry') for c in root if c.get('id')=='layout-region' or c.get('ociCollectedRegion')=='1' or c.get('ociExternalRegion')=='1']
    if not frames:return None
    x=min(float(g.get('x',0)) for g in frames);y=min(float(g.get('y',0)) for g in frames)
    return x,y,max(float(g.get('x',0))+float(g.get('width')) for g in frames)-x,max(float(g.get('y',0))+float(g.get('height')) for g in frames)-y
