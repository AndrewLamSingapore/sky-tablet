"""Versioned research atlas overlay; preserve the original evidence graph contract."""
import argparse
import html
import json
import sqlite3
import sys
from contextlib import closing
from pathlib import Path
from urllib.parse import urlsplit

LABS=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(LABS/'evidence'))
from registry import build
from graph import project, PROGRAMMES

SEED=Path(__file__).with_name('atlas.json')
FIELDS={'id','programme','title','url','kind','locator','statement','hypothesis','test','limitation','review','reviewed_on'}
PROGRAMME_IDS={p for p,_ in PROGRAMMES}

def load(path=SEED):
    data=json.loads(Path(path).read_text(encoding='utf-8'))
    if data.get('version')!=1 or not isinstance(data.get('records'),list):
        raise ValueError('Unsupported atlas schema')
    ids=set()
    for r in data['records']:
        if set(r)!=FIELDS or any(not isinstance(v,str) or not v.strip() for v in r.values()):
            raise ValueError('Invalid atlas record')
        if r['id'] in ids or not r['id'].startswith('A') or r['programme'] not in PROGRAMME_IDS-{'P02'}:
            raise ValueError('Invalid record identity or programme')
        u=urlsplit(r['url'])
        if u.scheme!='https' or not u.hostname or u.username or u.password:
            raise ValueError('Invalid source URL')
        ids.add(r['id'])
    if {r['programme'] for r in data['records']}!=PROGRAMME_IDS-{'P02'}:
        raise ValueError('Missing programme')
    return data

def expanded_graph(data=None):
    if data is None: data=load()
    with closing(build(sqlite3.connect(':memory:'))) as db:
        graph=project(db)
    graph['version']=3
    graph['limitation']='Explicit attributed research relationships; no causal inference, confirmed hypothesis, or scientific consensus claim.'
    for n in graph['nodes']:
        if n['kind']=='programme' and n['id']!='P02':
            n['status']='Initial source-linked research; independent review pending'
    for r in data['records']:
        s,c,h=(r['id']+'-'+k for k in ('S','C','H'))
        graph['nodes'].extend([
            {'id':s,'kind':'source','label':r['title'],'record':{k:r[k] for k in ('title','url','kind','locator','review','reviewed_on')}},
            {'id':c,'kind':'claim','label':r['statement'],'record':{k:r[k] for k in ('statement','limitation','review')}},
            {'id':h,'kind':'hypothesis','label':r['hypothesis'],'record':{'statement':r['hypothesis'],'test':r['test'],'status':'Open research question; not a verified finding'}}
        ])
        graph['edges'].extend([
            {'from':s,'to':c,'role':'source_for','note':'Attribution, not independent confirmation.'},
            {'from':r['programme'],'to':h,'role':'investigates','note':'Research question, not an established conclusion.'},
            {'from':c,'to':h,'role':'context','note':r['limitation']}
        ])
    ids=[n['id'] for n in graph['nodes']]
    if len(ids)!=len(set(ids)) or any(e['from'] not in ids or e['to'] not in ids for e in graph['edges']):
        raise ValueError('Invalid graph projection')
    return graph

def atlas_content(data=None):
    if data is None: data=load()
    esc=lambda x:html.escape(x,quote=True)
    names=dict(PROGRAMMES)
    cards=[]
    for r in data['records']:
        cards.append(f'<article class="panel"><p class="tag">{esc(r["programme"])} · {esc(names[r["programme"]])}</p><h2>{esc(r["title"])}</h2><p><strong>Source type:</strong> {esc(r["kind"])}</p><p>{esc(r["statement"])}</p><h3>Open question</h3><p>{esc(r["hypothesis"])}</p><h3>Proposed test</h3><p>{esc(r["test"])}</p><p><strong>Limit:</strong> {esc(r["limitation"])}</p><p class="muted">{esc(r["review"])} · {esc(r["reviewed_on"])}</p><a href="{esc(r["url"])}">Read source</a> · {esc(r["locator"])}</article>')
    return '<p class="tag">Genesis V6 · Scientific Discovery Atlas</p><h1>Seven research programmes.</h1><p>Follow the evidence, separate interpretation from observation, and ask what could disprove a claim. Initial research records are not independently reviewed discoveries.</p><p><a href="/research/atlas-graph.html">Explore the expanded knowledge graph</a> · <a href="/research/data/atlas.json">Download the atlas data</a> · <a href="/research/data/atlas-graph.json">Download the expanded graph</a></p><div class="grid"><article class="panel"><p class="tag">P02 · Mathematics and geometry</p><h2>Operation 43,200</h2><p>Original five claims and three competing hypotheses remain available. A numerical match cannot establish ancient intent.</p><a href="/research/evidence.html">Explore original evidence</a> · <a href="/#lab">Run the calculator</a></article>'+''.join(cards)+'</div>'

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--graph',action='store_true')
    args=parser.parse_args()
    print(json.dumps(expanded_graph() if args.graph else load(),ensure_ascii=False,indent=2,allow_nan=False))
