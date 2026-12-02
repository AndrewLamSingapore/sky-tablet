"""Read-only graph projection of the Genesis evidence registry; no inferred causal links."""
import argparse
import json
import sqlite3
from collections import deque
from pathlib import Path
from registry import build, ROOT

PROGRAMMES = [
    ('P01', 'Origins of civilisation'), ('P02', 'Mathematics and geometry'),
    ('P03', 'Astronomy and precession'), ('P04', 'Submerged landscapes'),
    ('P05', 'Myth and knowledge transmission'), ('P06', 'Consciousness'),
    ('P07', 'Computational foundations of reality'),
]

def project(db):
    nodes = [{'id': i, 'kind': 'programme', 'label': label, 'status': 'initial study' if i == 'P02' else 'planned; no evidence loaded'} for i, label in PROGRAMMES]
    edges = []
    for table, label in [('source', 'title'), ('claim', 'statement'), ('hypothesis', 'statement')]:
        for row in db.execute(f'SELECT * FROM {table} ORDER BY id'):
            r = dict(row)
            nodes.append({'id': r['id'], 'kind': table, 'label': r[label], 'record': r})
            if table == 'claim': edges.append({'from': r['source_id'], 'to': r['id'], 'role': 'source_for', 'note': 'Attribution, not independent confirmation.'})
            if table == 'hypothesis': edges.append({'from': 'P02', 'to': r['id'], 'role': 'investigates', 'note': 'Operation 43,200 study scope.'})
    for row in db.execute('SELECT * FROM relation ORDER BY claim_id,hypothesis_id,role'):
        r = dict(row)
        edges.append({'from': r['claim_id'], 'to': r['hypothesis_id'], 'role': r['role'], 'note': r['note']})
    ids = [n['id'] for n in nodes]
    if len(ids) != len(set(ids)) or any(e['from'] not in ids or e['to'] not in ids for e in edges):
        raise ValueError('Invalid graph identity or reference')
    return {'version': 2, 'limitation': 'Explicit research relationships only; not causal, statistical or historical proof.', 'nodes': nodes, 'edges': edges}

def find(graph, query):
    q = query.casefold()
    return [n for n in graph['nodes'] if q in json.dumps(n, ensure_ascii=False).casefold()]

def neighbourhood(graph, start, depth=1):
    if not 0 <= depth <= 3: raise ValueError('Depth must be 0–3')
    if start not in {n['id'] for n in graph['nodes']}: raise ValueError('Unknown node')
    seen = {start}; queue = deque([(start, 0)])
    while queue:
        node, distance = queue.popleft()
        if distance == depth: continue
        for edge in graph['edges']:
            other = edge['to'] if edge['from'] == node else edge['from'] if edge['to'] == node else None
            if other is not None and other not in seen:
                seen.add(other); queue.append((other, distance+1))
    return {**graph, 'nodes': [n for n in graph['nodes'] if n['id'] in seen], 'edges': [e for e in graph['edges'] if e['from'] in seen and e['to'] in seen]}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--seed', type=Path, default=ROOT/'seed.json')
    p.add_argument('--query'); p.add_argument('--node'); p.add_argument('--depth', type=int, default=1)
    p.add_argument('--output', type=Path)
    a = p.parse_args()
    try:
        with sqlite3.connect(':memory:') as db: graph = project(build(db, a.seed))
        if a.node: graph = neighbourhood(graph, a.node, a.depth)
        if a.query is not None: graph = find(graph, a.query)
        data = json.dumps(graph, indent=2, ensure_ascii=False, allow_nan=False)
        if a.output:
            with a.output.open('x', encoding='utf-8') as f: f.write(data+'\n')
        else: print(data)
    except (ValueError, OSError, sqlite3.Error, KeyError) as exc: p.error(str(exc))

if __name__ == '__main__': main()
