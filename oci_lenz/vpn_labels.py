"""Editable inline VPN labels on observed IPSec-to-CPE configuration edges."""


def label_values(root,nodes):
    return {c.get('id'):'Site-to-Site VPN' for c in root
            if c.get('edge')=='1' and c.get('visible')!='0'
            and c.get('ociRelationKind')=='cpe_id'
            and nodes.get(c.get('source'),{}).get('kind')=='ipsec'}


def apply_vpn_labels(root,nodes):
    labels=label_values(root,nodes)
    for cell in list(root):
        if cell.get('id') not in labels:continue
        cell.set('value',labels[cell.get('id')]);cell.set('ociVPNLabelProjection','1')
        cell.set('style',cell.get('style','')+'textOpacity=100;fontSize=12;labelBackgroundColor=#F7F6F3;align=center;verticalAlign=middle;')
        geometry=cell.find('mxGeometry');geometry.set('x','0');geometry.set('y','0')
        for offset in geometry.findall("mxPoint[@as='offset']"):geometry.remove(offset)
        # Paint the label after the wires so another line cannot strike it out.
        root.remove(cell);root.append(cell)
