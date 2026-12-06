"""Explicit presentation panels; resource ownership/evidence is unchanged."""
import xml.etree.ElementTree as E
from .model import graph


def validate_groups(snapshot):
    """Validate explicit VCN membership without inferring any service groups."""
    nodes,_=graph(snapshot);seen=set()
    for group in snapshot.get('presentation',{}).get('groups',[]):
        for vcn in group['vcn_ids']:
            if vcn in seen or nodes.get(vcn,{}).get('kind')!='vcn':
                raise ValueError('invalid presentation membership')
            seen.add(vcn)


def panels(snapshot):
    """Split only user-specified panels by observed geography, never infer groups."""
    from .inventory_scope import regions,region_frames
    selected=regions(snapshot);frames=region_frames(snapshot);resources={r['id']:r for r in snapshot['resources']};result=[]
    for i,g in enumerate(snapshot.get('presentation',{}).get('groups',[])):
        by_region={}
        for vcn in g['vcn_ids']:
            region=resources[vcn].get('region',selected[0] if len(selected)==1 else None)
            if region not in frames:raise ValueError('presentation region mismatch')
            by_region.setdefault(region,[]).append(vcn)
        if not by_region:
            if len(selected)>1:raise ValueError('empty presentation group needs an explicit region')
            by_region[selected[0]]=[]
        for region,vcns in sorted(by_region.items()):
            key='layout-service-'+str(i)+(('-r'+str(selected.index(region))) if len(selected)>1 else '')
            result.append(dict(id=key,label=g['label'],vcn_ids=vcns,parent=frames[region]))
    return result


def service_frames(doc,snapshot):
    groups=snapshot.get('presentation',{}).get('groups',[])
    if not groups:return
    validate_groups(snapshot)
    from .inventory_scope import region_frames
    root=doc.find('diagram/mxGraphModel/root');cells={c.get('id'):c for c in root}
    cursors={f:24 for f in region_frames(snapshot).values()};heights={f:0 for f in cursors}
    for group in panels(snapshot):
        key=group['id'];parent=group['parent'];width=24;height=64
        frame=E.SubElement(root,'mxCell',id=key,value=group['label'],vertex='1',parent=parent,
                           style='rounded=0;fillColor=#FAF9F6;strokeColor=#B6C6CB;whiteSpace=wrap;html=0;fontSize=15;fontStyle=1;fontColor=#213A44;align=left;verticalAlign=top;spacing=14;')
        cells[key]=frame
        for vcn in group['vcn_ids']:
            c=cells[vcn];c.set('parent',key);g=c.find('mxGeometry')
            g.set('x',str(width));g.set('y','64');width+=float(g.get('width'))+24
            height=max(height,64+float(g.get('height'))+24)
        E.SubElement(frame,'mxGeometry',x=str(cursors[parent]),y='64',width=str(max(width,260)),height=str(max(height,100)),**{'as':'geometry'})
        cursors[parent]+=max(width,260)+24;heights[parent]=max(heights[parent],height)
    for key,c in list(cells.items()):
        if not key.startswith('layout-compartment-'):continue
        if not any(v.get('parent')==key and v.get('vertex')=='1' for v in root):root.remove(c);cells.pop(key);continue
        parent=c.get('parent');g=c.find('mxGeometry');g.set('x',str(cursors[parent]));g.set('y','64')
        cursors[parent]+=float(g.get('width'))+24;heights[parent]=max(heights[parent],float(g.get('height')))
    for parent,cursor in cursors.items():
        g=cells[parent].find('mxGeometry');g.set('width',str(cursor));g.set('height',str(heights[parent]+88))
    for c in root:
        if c.get('edge')!='1':continue
        parents=[];p=cells[c.get('source')].get('parent')
        while p in cells:parents.append(p);p=cells[p].get('parent')
        parents.append('1');p=cells[c.get('target')].get('parent')
        while p not in parents:p=cells[p].get('parent')
        c.set('parent',p)
