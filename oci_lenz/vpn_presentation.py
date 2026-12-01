"""Lightweight VPN grouping with an official header symbol, never a new node."""
import math


def header_metrics(text,width,font=12):
    from .typography import header_metrics as measure
    return measure(text,width-38,font)


def decorate(root,nodes):
    from .draw import icon
    for cell in list(root):
        if nodes.get(cell.get('id'),{}).get('kind')!='ipsec':continue
        owner=cell.get('id');key=owner+'-i-vpn-header'
        icon(root,key,'vpn_symbol',12,10,size=26)
        group=root.find("mxCell[@id='"+key+"-icon']")
        group.set('parent',owner);group.set('ociVPNHeaderIcon','1')
        cell.set('ociVPNHeader','1')
        cell.set('style',cell.get('style','')+'spacingLeft=38;')


def header_rectangles(root,box):
    return [(c.get('parent'),box(c.get('id'))) for c in root
            if c.get('ociVPNHeaderIcon')=='1' and c.get('visible')!='0']


def validate_headers(doc,nodes):
    for root in doc.findall('diagram/mxGraphModel/root'):
        cells={c.get('id'):c for c in root};owners=set()
        for icon in root.findall("mxCell[@ociVPNHeaderIcon='1']"):
            owner=icon.get('parent');parent=cells.get(owner)
            if owner in owners or nodes.get(owner,{}).get('kind')!='ipsec' or parent is None:
                raise ValueError('invalid VPN header owner')
            owners.add(owner)
            if icon.get('id')!=owner+'-i-vpn-header-icon' or 'Library.xml:211' not in icon.get('ociOfficialIcon',''):
                raise ValueError('missing official VPN header symbol')
            g=icon.find('mxGeometry');pg=parent.find('mxGeometry')
            x,y,w,h=(float(g.get(k,0)) for k in ('x','y','width','height'))
            if not all(math.isfinite(v) for v in (x,y,w,h)) or x<0 or y<0 or w<=0 or h<=0 or x+w>50 or y+h>48 or x+w>float(pg.get('width')) or y+h>float(pg.get('height')):
                raise ValueError('VPN header icon clipping')
            if not any(c.get('parent')==icon.get('id') and 'image=data:image/svg+xml,' in c.get('style','') for c in root):
                raise ValueError('missing VPN header artwork')
        if any(c.get('ociVPNHeader')=='1' and c.get('id') not in owners for c in root):
            raise ValueError('missing VPN header icon')


def layout_issues(scene,plan):
    """Fresh layouts stack real tunnels; legacy saved plans are not rewritten."""
    boxes={p['id']:p for p in plan.get('placements',[])};owners={};issues=[]
    for key,item in scene['items'].items():
        parent=item.get('parent')
        if item['kind']=='ipsec_tunnel' and scene['items'].get(parent,{}).get('kind')=='ipsec' and key in boxes:
            owners.setdefault(parent,[]).append(key)
    for owner,keys in sorted(owners.items()):
        centers=[boxes[k]['x']+boxes[k]['width']/2 for k in keys]
        if max(centers)-min(centers)>8:
            issues.append('VPN tunnels must stack vertically '+owner)
    return issues
