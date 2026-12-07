"""Deterministic overview geometry and minimum ownership lane rules."""
from collections import defaultdict
from math import ceil, sqrt

from .network_layout import orient_seed


def root_of(items, key):
    while items[key]['parent'] in items:
        key = items[key]['parent']
    return key


def add_requirements(request):
    items = request['items']
    owned = defaultdict(list)
    for edge in request['edges']:
        child, owner = edge['source'], edge['target']
        parent = items[child]['parent']
        if (edge['kind'] in ('lb_id', 'api_gateway_id') and parent
                and items[owner]['parent'] == parent and items[parent]['kind'] == 'subnet'):
            owned[owner].append(child)
    roots = [key for key, item in items.items() if item.get('collected_region')]
    mirrored = roots[1::2]
    for group in request.get('network_groups', []):
        if group['kind'] == 'drg' and root_of(items, group['drg']) in mirrored:
            group['mirrored'] = True
    request['standard_layout'] = {
        'owner_rows': [{'owner': owner, 'children': sorted(children)} for owner, children in sorted(owned.items())],
        'mirrored_regions': mirrored,
    }


def placement_issues(scene, boxes):
    for group in scene['request']['standard_layout']['owner_rows']:
        owner, children = group['owner'], group['children']
        if owner not in boxes or any(k not in boxes for k in children):
            continue
        a = boxes[owner]
        nearest = min(boxes[k]['x'] for k in children) - a['x'] - a['width']
        if not 16 <= nearest <= 112 or any(boxes[k]['y'] < a['y'] for k in children):
            yield 'ownership lane ' + owner


def pack_subnets(keys, sizes, top):
    """Pack real subnet rectangles on the lowest available shelf."""
    if not keys:
        return {}, 0, top
    gap = 76
    total = sum((sizes[k][0]+gap)*(sizes[k][1]+gap) for k in keys)
    widest = max(sizes[k][0] for k in keys)
    order = sorted(keys, key=lambda k: (-sizes[k][1], -sizes[k][0], k))
    best = None
    for limit in sorted({max(widest, round(sqrt(total)*ratio)) for ratio in (1, 1.25, 1.55)}):
        boxes = {}
        for key in order:
            w, h = sizes[key]
            choices = []
            for x in {28, *(left+sizes[k][0]+gap for k,(left,_) in boxes.items())}:
                if x+w>28+limit:
                    continue
                y=top
                while True:
                    overlaps = [bottom+sizes[k][1]+gap for k,(left,bottom) in boxes.items()
                                if x<left+sizes[k][0]+gap and left<x+w+gap
                                and y<bottom+sizes[k][1]+gap and bottom<y+h+gap]
                    if not overlaps:
                        break
                    y=max(overlaps)
                choices.append((y,x))
            y,x=min(choices)
            boxes[key]=(x,y)
        width=max(x+sizes[k][0] for k,(x,_) in boxes.items())+28
        bottom=max(y+sizes[k][1] for k,(_,y) in boxes.items())
        score=max(width,bottom-top)+.3*sqrt(width*(bottom-top))
        if best is None or score<best[0]:
            best=(score,boxes,width,bottom)
    _,boxes,width,bottom=best
    return boxes,width,bottom


def seed(scene):
    items=scene['items']
    request=scene['request']
    standard=request['standard_layout']
    children=defaultdict(list)
    for key,item in items.items():
        children[item['parent']].append(key)
    owners={g['owner']:g['children'] for g in standard['owner_rows']}
    gateways={g['vcn']:g['members'] for g in request.get('gateway_groups',[])}
    sizes,relative={},{}
    kind=lambda k:items[k]['kind']

    def measure(key):
        item=items[key]
        width,height=item['min_width'],item['min_height']
        members=children[key]
        docked=gateways.get(key,[])
        ordinary=[k for k in members if k not in docked]
        if not members:
            sizes[key]=(width,height)
            return
        for k in members:
            measure(k)
        y=max(64,item.get('header_height',48)+14)
        if kind(key)=='subnet':
            grouped=set()
            for owner in (k for k in ordinary if k in owners):
                tags=owners[owner]
                grouped.update([owner,*tags])
                relative[owner]=(24,y)
                owner_width,owner_height=sizes[owner]
                bottom=y+owner_height
                columns=ceil(len(tags)/10)
                per_column=ceil(len(tags)/columns)
                x=24+owner_width+32
                for i in range(0,len(tags),per_column):
                    column=tags[i:i+per_column]
                    top=y+44
                    widest=max(sizes[k][0] for k in column)
                    for k in column:
                        relative[k]=(x,top)
                        top+=sizes[k][1]+12
                    width=max(width,x+widest+24)
                    x+=widest+56
                    bottom=max(bottom,top-12)
                y=bottom+38
            ordinary=sorted((k for k in ordinary if k not in grouped),key=lambda k:(kind(k),k))
        if kind(key)=='vcn':
            subnets=[k for k in ordinary if kind(k)=='subnet']
            positions,w,bottom=pack_subnets(subnets,sizes,y)
            relative.update(positions)
            if subnets:
                width=max(width,w)
                y=bottom+46
                ordinary=[k for k in ordinary if kind(k)!='subnet']
        if kind(key) in ('compartment','service_group'):
            for k in [k for k in ordinary if kind(k)=='vcn']:
                w,h=sizes[k]
                relative[k]=(28,y)
                overflow=max((sizes[g][0]/2 for g in gateways.get(k,[])),default=0)
                width=max(width,w+overflow+56)
                y+=h+64
            ordinary=[k for k in ordinary if kind(k)!='vcn']
        column_count={'subnet':4,'ipsec':1,'cross_connect_group':1,
                      'compartment':8,'service_group':5,'vcn':4}.get(kind(key),2)
        gap=24 if kind(key)=='subnet' else 32
        for i in range(0,len(ordinary),column_count):
            row=ordinary[i:i+column_count]
            x=24
            for k in row:
                w,_=sizes[k]
                relative[k]=(x,y)
                x+=w+gap
            width=max(width,x-gap+24)
            y+=max(sizes[k][1] for k in row)+gap
        if docked:
            width+=max(sizes[k][0] for k in docked)/2+24
            total=sum(sizes[k][1] for k in docked)+8*(len(docked)-1)
            y=max(y,max(64,item.get('header_height',48)+14)+total+24)
            offset=y-total-24
            for k in docked:
                w,h=sizes[k]
                relative[k]=(width-w/2,offset)
                offset+=h+8
        sizes[key]=(width,max(height,y))

    roots=children['']
    ordered=sorted(roots,key=lambda k:(not items[k].get('collected_region',False),k!=scene['region'],k))
    all_positions=[]
    cursor=20
    for root in ordered:
        measure(root)
        members={k for k in items if root_of(items,k)==root}
        placements=[]
        def place(key,x,y):
            w,h=sizes[key]
            placements.append(dict(id=key,x=x,y=y,width=w,height=h))
            for child in children[key]:
                dx,dy=relative[child]
                place(child,x+dx,y+dy)
        place(root,cursor,90)
        local_groups=[]
        for g in request.get('network_groups',[]):
            if g['kind']=='drg' and g['drg'] in members:
                local_groups.append({k:[v for v in value if v in members] if isinstance(value,list) else value
                                     for k,value in g.items()})
        orient_seed({**scene,'region':root,'items':{k:items[k] for k in members},
                     'request':{'network_groups':local_groups}},placements)
        organize_external(scene,root,placements,local_groups)
        if root in standard['mirrored_regions']:
            mirror_branches(items,root,placements)
        all_positions.extend(placements)
        cursor=max(p['x']+p['width'] for p in placements)+104
    return {'version':2,'scene_signature':scene['signature'],'placements':all_positions,'routes':[]}


def mirror_branches(items, root, placements):
    boxes={p['id']:p for p in placements}
    frame=boxes[root]
    shifts={k:2*frame['x']+frame['width']-2*b['x']-b['width']
            for k,b in boxes.items() if items[k]['parent']==root}
    for k,box in boxes.items():
        ancestor=k
        while ancestor in items and ancestor not in shifts:
            ancestor=items[ancestor]['parent']
        box['x']+=shifts.get(ancestor,0)


def organize_external(scene, root, placements, groups):
    """Pair observed VPNs with their CPEs and park unrelated CPEs together."""
    items=scene['items']
    boxes={p['id']:p for p in placements}
    frame=boxes[root]
    children={k for k in boxes if items[k]['parent']==root}
    paired_vpns=[g for g in scene['request'].get('network_groups',[])
                 if g['kind']=='vpn' and g['connection'] in children and g.get('cpe') in children]
    used={g['cpe'] for g in paired_vpns}
    movable=[g for g in paired_vpns if len(groups)==1 and g['connection'] in groups[0]['ipsec_members']]
    if movable and all(not g['tunnels'] for g in movable):
        drg=boxes[groups[0]['drg']]
        vpn_x=drg['x']+drg['width']+96
        cpe_x=vpn_x+max(boxes[g['connection']]['width'] for g in movable)+100
        y=min(boxes[k]['y'] for g in movable for k in (g['cpe'],g['connection']))
        centers=defaultdict(list)
        for g in sorted(movable,key=lambda g:(g['cpe'],g['connection'])):
            vpn,cpe=boxes[g['connection']],boxes[g['cpe']]
            row_height=max(vpn['height'],cpe['height'])
            center=y+row_height/2
            vpn.update(x=vpn_x,y=center-vpn['height']/2)
            centers[g['cpe']].append(center)
            y+=row_height+16
        for k,ys in centers.items():
            boxes[k].update(x=cpe_x,y=sum(ys)/len(ys)-boxes[k]['height']/2)
        below=[k for k in groups[0].get('fastconnect_members',[]) if k in children]
        if below:
            shift=max(0,y+48-min(boxes[k]['y'] for k in below))
            for k in below:
                boxes[k]['y']+=shift
    unrelated=sorted(k for k in children if items[k]['kind']=='cpe' and k not in used)
    if unrelated:
        occupied=[p for p in placements if p['id']!=root and p['id'] not in unrelated]
        gap=24
        pitch_x=max(boxes[k]['width'] for k in unrelated)+gap
        pitch_y=max(boxes[k]['height'] for k in unrelated)+gap
        x=max((p['x']+p['width'] for p in occupied),default=frame['x'])+44
        y=frame['y']+max(64,items[root].get('header_height',48)+14)
        if used:
            x=min(boxes[k]['x'] for k in used)
            after=max(boxes[k]['y']+boxes[k]['height'] for k in used|{g['connection'] for g in paired_vpns})
            # Start below the VPN row and advance beyond any occupied bands.
            candidates=[p['y']+p['height'] for p in occupied
                        if p['x']<x+min(2,len(unrelated))*pitch_x and p['x']+p['width']>x]
            y=max([after,*candidates])+gap
        for i,k in enumerate(unrelated):
            boxes[k].update(x=x+(i%2)*pitch_x,y=y+(i//2)*pitch_y)
    if groups or unrelated:
        frame['width']=max(p['x']+p['width'] for p in placements if p['id']!=root)-frame['x']+28
        frame['height']=max(p['y']+p['height'] for p in placements if p['id']!=root)-frame['y']+28
