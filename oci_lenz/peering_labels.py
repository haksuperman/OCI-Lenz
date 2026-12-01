"""Native inline labels describe local peering without changing API edges."""


def local_label_values(root,nodes):
    seen=set();labels={}
    cells=sorted(root,key=lambda c:(int(c.get('id','')[5:]) if c.get('id','').startswith('edge-') and c.get('id','')[5:].isdigit() else -1,c.get('id','')))
    for cell in cells:
        if cell.get('edge')!='1' or cell.get('visible')=='0' or cell.get('ociRelationKind')!='peer_id':continue
        source,target=cell.get('source'),cell.get('target')
        if nodes.get(source,{}).get('kind')!='lpg':continue
        pair=tuple(sorted((source,target)))
        labels[cell.get('id')]='' if pair in seen else 'Local Peering';seen.add(pair)
    return labels


def apply_local_peering_labels(root,nodes):
    labels=local_label_values(root,nodes)
    for cell in list(root):
        if cell.get('id') not in labels:continue
        value=labels[cell.get('id')];cell.set('value',value);cell.set('ociLocalPeeringProjection','1')
        if not value:continue
        cell.set('ociPeeringLabel','local')
        cell.set('style',cell.get('style','')+'textOpacity=100;fontSize=12;labelBackgroundColor=#F7F6F3;align=center;verticalAlign=middle;')
        geometry=cell.find('mxGeometry');geometry.set('x','0');geometry.set('y','0')
        for offset in geometry.findall("mxPoint[@as='offset']"):geometry.remove(offset)
        root.remove(cell);root.append(cell)
