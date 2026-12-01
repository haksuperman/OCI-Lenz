"""Gateway-only boundary presentation; API VCN ownership stays immutable."""
import math
import xml.etree.ElementTree as E

KINDS=('internet','nat','service')


def plan_extent(scene,boxes,key):
    p=dict(boxes[key])
    if scene['items'][key]['kind']=='vcn':
        right=max([p['x']+p['width']]+[b['x']+b['width'] for k,b in boxes.items() if scene['items'][k]['parent']==key and scene['items'][k].get('boundary_side')=='right'])
        p['width']=right-p['x']
    return p


def plan_docked(item,p,parent,header):
    return (item.get('boundary_side')=='right' and abs(p['x']+p['width']/2-parent['x']-parent['width'])<.001
            and p['x']>=parent['x']+12 and p['y']>=parent['y']+header and p['y']+p['height']<=parent['y']+parent['height']-12)


def decorate(root,nodes):
    cells={c.get('id'):c for c in root}
    for key,r in nodes.items():
        c=cells.get(key);parent=cells.get(r.get('vcn_id'))
        if r['kind'] not in KINDS or c is None or parent is None or nodes.get(r.get('vcn_id'),{}).get('kind')!='vcn':continue
        if c.get('parent')!=r['vcn_id']:raise ValueError('gateway VCN parent mismatch')
        c.set('ociGatewayBoundary','right')
        glyph=cells.get(key+'-icon')
        if glyph is None:continue
        g=c.find('mxGeometry');cx,cy=(float(g.get(f,0)) for f in ('x','y'))
        options=dict(p.split('=',1) for p in c.get('style','').split(';') if '=' in p)
        x,y,w,h=(float(options['ociContent'+f]) for f in ('X','Y','W','H'))
        # A sibling background is painted before the whole resource, including
        # its native label. A child plate would paint over the parent's label.
        plate=E.Element('mxCell',id=key+'-i-vcn-backplate',parent=r['vcn_id'],value='',vertex='1',style='rounded=0;fillColor=#F7F6F3;strokeColor=none;')
        E.SubElement(plate,'mxGeometry',x=str(cx+x-3),y=str(cy+y-3),width=str(w+6),height=str(h+6),**{'as':'geometry'})
        root.insert(list(root).index(c),plate)



def native_docked(cell,nodes,cells):
    key=cell.get('id');r=nodes.get(key,{})
    if cell.get('ociGatewayBoundary')!='right':return False
    parent=cells.get(cell.get('parent'));owner=r.get('vcn_id')
    if r.get('kind') not in KINDS or owner!=cell.get('parent') or nodes.get(owner,{}).get('kind')!='vcn' or parent is None:
        raise ValueError('invalid gateway boundary identity')
    g=cell.find('mxGeometry');pg=parent.find('mxGeometry')
    x,y,w,h=(float(g.get(f,0)) for f in ('x','y','width','height'))
    pw,ph=float(pg.get('width')),float(pg.get('height'))
    from .typography import header_metrics
    header=header_metrics(parent.get('value',''),pw,12)['header_height']
    if not all(math.isfinite(v) for v in (x,y,w,h,pw,ph)) or min(w,h)<=0 or abs(x+w/2-pw)>.001 or x<12 or y<header or y+h>ph-12:raise ValueError('gateway must straddle VCN right border below title')
    return True


def native_width(key,cells,nodes):
    cell=cells[key];w=float(cell.find('mxGeometry').get('width'))
    if nodes.get(key,{}).get('kind')=='vcn':
        for c in cells.values():
            if c.get('parent')==key and c.get('ociGatewayBoundary')=='right':
                native_docked(c,nodes,cells);g=c.find('mxGeometry');w=max(w,float(g.get('x'))+float(g.get('width')))
    return w


def validate_groups(root,nodes):
    cells={c.get('id'):c for c in root}
    for c in root:
        if c.get('ociGatewayBoundary') is not None:native_docked(c,nodes,cells)
    for key,r in nodes.items():
        if r['kind']!='vcn' or key not in cells:continue
        members=[c for c in root if c.get('parent')==key and c.get('visible')!='0' and nodes.get(c.get('id'),{}).get('kind') in KINDS]
        if not any(c.get('ociGatewayBoundary')=='right' for c in members):continue
        if any(c.get('ociGatewayBoundary')!='right' for c in members):raise ValueError('partial gateway boundary group')
        gs=sorted((c.find('mxGeometry') for c in members),key=lambda g:float(g.get('y')))
        bottom=float(gs[-1].get('y'))+float(gs[-1].get('height'))
        inset=float(cells[key].find('mxGeometry').get('height'))-bottom
        if not 12<=inset<=40:raise ValueError('gateway boundary group must stay near bottom')
        if any(not 0<=float(b.get('y'))-float(a.get('y'))-float(a.get('height'))<=12 for a,b in zip(gs,gs[1:])):
            raise ValueError('gateway boundary group must remain compact')
