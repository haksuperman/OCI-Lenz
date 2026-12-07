"""Presentation rules shared by new CLI diagrams across inventories."""
from collections import Counter, defaultdict
from html import escape
from ipaddress import ip_address, ip_network
import re

from .load_balancers import LOAD_BALANCER_KINDS

POLICY = 'standard_overview'
DIRECT_BACKEND_SET_LIMIT = 3
INDEX_HIDDEN = {'file_export', 'ipsec_tunnel'}


def enabled(snapshot):
    return snapshot.get('presentation', {}).get(POLICY) is True


def ip_label(registration):
    try:
        return str(ip_address(registration.get('ip_address') or registration.get('target_ip_address')))
    except ValueError:
        return None


def project(snapshot, nodes, edges):
    """Return display-only suppressions and local notes; preserve canonical edges."""
    dense_owners = Counter(node.get('lb_id') for node in nodes.values() if node['kind'] == 'backend_set')
    dense = {key for key, node in nodes.items()
             if node['kind'] == 'backend_set' and dense_owners[node.get('lb_id')] > DIRECT_BACKEND_SET_LIMIT
             and nodes.get(node.get('lb_id'), {}).get('kind') in LOAD_BALANCER_KINDS}
    hidden = {k for k, node in nodes.items() if node['kind'] in INDEX_HIDDEN | {'backend_endpoint'}}
    suppressed = set()
    backend_edges = defaultdict(list)
    api_edges = defaultdict(list)
    peers = {}
    visible_peers = set()
    targets = defaultdict(set)
    masked = snapshot.get('presentation', {}).get('redacted', False)
    for i, e in enumerate(edges):
        source, target, kind = e['source'], e['target'], e['kind']
        targets[target].add(kind)
        if kind == 'backend':
            backend_edges[source].append(e)
            if source in dense or nodes[target]['kind'] in ('unknown', 'backend_endpoint'):
                suppressed.add(i)
        if kind == 'api_backend':
            api_edges[source].append(e)
            suppressed.add(i)
        if kind == 'peer_id' and source != target and nodes[source]['kind'] == nodes[target]['kind'] == 'rpc':
            if (target, source) in peers:
                suppressed.add(i)
                visible_peers.add(peers[target, source])
            else:
                peers[source, target] = i
    hidden.update(k for k, kinds in targets.items() if kinds == {'api_backend'} and nodes[k]['kind'] == 'unknown')
    notes = {}
    for source, node in nodes.items():
        if node['kind'] != 'backend_set':
            continue
        registrations = node.get('backends', [])
        if source in dense:
            selected = registrations
        else:
            selected = [reg for reg, edge in zip(registrations, backend_edges[source])
                        if nodes[edge['target']]['kind'] in ('unknown', 'backend_endpoint')]
        if not selected and registrations:
            continue
        ips = sorted({value for reg in selected if (value := ip_label(reg))})
        unresolved = sum(ip_label(reg) is None for reg in selected)
        lines = list(ips) if not masked else (['IP 숨김'] if ips else [])
        if unresolved:
            lines.append(f'IP 미확인 {unresolved}건')
        if not registrations:
            status = node.get('backends_status')
            lines.append({'ok': '등록 없음', 'unavailable': '백엔드 조회 불가'}
                         .get(status, '백엔드 조회 상태 미확인'))
        notes[source] = ('백엔드 IP' if source in dense else '백엔드 상태', lines)
    for source, node in nodes.items():
        if node['kind'] != 'api_deployment':
            continue
        labels = []
        for edge in api_edges[source]:
            target = nodes[edge['target']]
            if target['kind'] == 'unknown':
                suffix = edge['target'].removeprefix('unknown:api-backend:' + source + ':')
                refs = node.get('backends', [])
                ref = refs[int(suffix)] if suffix.isdecimal() and len(suffix) < 9 and int(suffix) < len(refs) else {}
                host = ref.get('host') or ''
                if not masked and re.fullmatch(r'[A-Za-z0-9.:-]{1,253}', host):
                    port = ref.get('port')
                    if isinstance(port, int) and 1 <= port <= 65535:
                        host = (f'[{host}]' if ':' in host else host) + f':{port}'
                    labels.append('대상 미확인 · ' + host)
                else:
                    labels.append('대상 미확인')
                continue
            names = {'compute': 'Compute', 'lb': 'LB', 'nlb': 'NLB', 'function': 'Function',
                     'object_storage_bucket': 'Bucket'}
            labels.append(names.get(target['kind'], target['kind']) + ' · ' + target['name'])
        notes[source] = ('설정된 백엔드', list(dict.fromkeys(labels)) or
                         ['백엔드 조회 불가' if node.get('backends_status') == 'unavailable' else '등록 없음'])
    return hidden, suppressed, visible_peers, notes


def apply_boundary_style(cell, kind):
    """OCI architecture toolkit palette with an editable Draw.io boundary."""
    palette = {
        'region': {'fillColor': '#F5F4F2', 'strokeColor': '#9E9892', 'fontColor': '#312D2A',
                   'strokeWidth': '1', 'rounded': '1', 'absoluteArcSize': '1', 'arcSize': '8'},
        'vcn': {'fillColor': 'none', 'strokeColor': '#AE562C', 'fontColor': '#AE562C', 'strokeWidth': '2',
                'dashed': '1', 'dashPattern': '4 3', 'html': '1'},
        'subnet': {'fillColor': 'none', 'strokeColor': '#AE562C', 'fontColor': '#AE562C', 'strokeWidth': '1',
                   'dashed': '1', 'dashPattern': '4 3', 'html': '1'},
        'compartment': {'fillColor': 'none', 'strokeColor': '#AE562C', 'fontColor': '#312D2A',
                        'strokeWidth': '1', 'dashed': '1', 'dashPattern': '1 1'},
    }
    updates = palette.get(kind)
    if not updates:
        return
    updates = {**updates, 'fontFamily': 'Oracle Sans, Arial'}
    pieces = [p for p in cell.get('style', '').split(';') if p and p.split('=', 1)[0] not in updates]
    cell.set('style', ';'.join([*pieces, *(f'{k}={v}' for k, v in updates.items())]) + ';')
    cell.set('ociToolkitBoundary', kind)
    if kind in ('vcn', 'subnet'):
        lines = []
        for line in cell.get('value', '').split('\n'):
            text = escape(line)
            try:
                if '/' not in line:
                    raise ValueError
                ip_network(line, strict=False)
            except ValueError:
                if line == 'OKE Pod Subnet':
                    text = f'<span style="color:#2F6473;font-size:10px">{text}</span>'
            else:
                text = f'<span style="color:#312D2A;font-weight:normal">{text}</span>'
            lines.append(text)
        cell.set('value', '<br>'.join(lines))


def index_resources(snapshot, resources):
    return [r for r in resources if not enabled(snapshot) or r['kind'] not in INDEX_HIDDEN]
