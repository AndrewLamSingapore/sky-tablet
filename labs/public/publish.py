"""Generate only allowlisted public research pages and JSON. No private or runtime records."""
import argparse
import json
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(LABS / p) for p in ('evidence','observatory','api','atlas','education')]
from registry import build, render as evidence_html
from graph import project
from explorer import render as graph_html
from preview import render as observatory_html
from cosmic_address import run as cosmic_address_run
from server import ResearchService
from atlas import load as atlas_load, expanded_graph, atlas_content
from education import PAGES as EDUCATION_PAGES

BASE = 'https://sky-tablet.vercel.app/research/'
SOURCE = 'https://github.com/AndrewLamSingapore/sky-tablet'
NAV = '<nav aria-label="Research navigation" style="padding:12px 0;display:flex;gap:16px;flex-wrap:wrap"><a href="/">Sky Tablet</a><a href="/research/index.html">Research centre</a><a href="/research/atlas.html">Discovery atlas</a><a href="/research/evidence.html">Evidence</a><a href="/research/graph.html">Knowledge graph</a><a href="/research/observatory.html">Observatory</a><a href="/research/cosmic-address.html">Cosmic address lab</a><a href="/research/api.html">Research data</a><a href="/research/publication.html">Publications</a><a href="/research/academy.html">Academy</a><a href="/research/documentary.html">Documentary</a><a href="/research/collections.html">Collections</a></nav>'
STYLE = 'body{margin:0;background:#101922;color:#eee8da;font:16px/1.6 system-ui,sans-serif}main,header,footer{max-width:1080px;margin:auto;padding:clamp(16px,4vw,40px)}a{color:#e5ca92}a:focus-visible{outline:3px solid #e5ca92;outline-offset:4px}h1{font:clamp(2.5rem,7vw,5rem)/1.05 Georgia,serif;margin:.4em 0}h2{line-height:1.2}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:16px}.panel{border:1px solid #435361;border-radius:12px;padding:20px;background:#172633;overflow-wrap:anywhere}.muted{color:#b8c4d0}.tag{color:#e5ca92;font-size:.8rem;text-transform:uppercase;letter-spacing:.12em}code{overflow-wrap:anywhere}li{margin:.6rem 0}'


def page(title, name, content):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} — Genesis</title><link rel="canonical" href="{BASE}{name}"><style>{STYLE}</style></head><body><header>{NAV}</header><main>{content}</main><footer><p class="muted">Independent educational research. <a href="{SOURCE}">Source and development history</a> · <a href="/research/NOTICE.txt">Astronomy attribution and licence</a></p></footer></body></html>'


def add_nav(html, name):
    canonical = f'<link rel="canonical" href="{BASE}{name}">'
    if '</head>' in html:
        html = html.replace('</head>', canonical+'</head>', 1)
    else:
        html = html.replace('<title>', canonical+'<title>', 1)
    if '<body>' in html:
        return html.replace('<body>', '<body><div style="max-width:1080px;margin:auto;padding:0 16px">'+NAV+'</div>', 1)
    return html.replace('<header>', '<header>'+NAV, 1)


def generate(output):
    root = Path(output)/'research'
    root.mkdir(parents=True,exist_ok=True)
    data = root/'data'
    data.mkdir(exist_ok=True)
    with closing(build(sqlite3.connect(':memory:'))) as db:
        graph = project(db)
        pages = {'evidence.html':evidence_html(db),'graph.html':graph_html(graph),'observatory.html':observatory_html()}
    for name,html in pages.items():
        (root/name).write_text(add_nav(html,name),encoding='utf-8')
    atlas = atlas_load()
    expanded = expanded_graph(atlas)
    (root/'atlas.html').write_text(page('Scientific discovery atlas','atlas.html',atlas_content(atlas)),encoding='utf-8')
    atlas_graph_html = graph_html(expanded).replace('Six programmes are empty placeholders.', 'Seven programmes have initial research records; independent review is pending.').replace('Genesis Knowledge Graph V2','Genesis Expanded Knowledge Graph V6')
    (root/'atlas-graph.html').write_text(add_nav(atlas_graph_html,'atlas-graph.html'),encoding='utf-8')
    for name,payload in [('atlas',atlas),('atlas-graph',expanded)]:
        (data/f'{name}.json').write_text(json.dumps(payload,indent=2,ensure_ascii=False,allow_nan=False)+'\n',encoding='utf-8')
    for name,(title,render) in EDUCATION_PAGES.items():
        (root/name).write_text(page(title,name,render()),encoding='utf-8')
    service = ResearchService()
    routes = {'claims':'/v1/claims','graph':'/v1/graph','experiment':'/v1/experiment?scale=43200','observatory':'/v1/observatory?epoch=-2500'}
    for name,route in routes.items():
        (data/f'{name}.json').write_text(json.dumps(service.dispatch(route),indent=2,ensure_ascii=False,allow_nan=False)+'\n',encoding='utf-8')
    manifest={'version':1,'mode':'public static snapshots','query_processing':'none; browser explorer performs interactive calculations and filtering','resources':{n:f'/research/data/{n}.json' for n in routes},'limitation':'Exploratory research, not proof of ancient intent or an independently validated scientific result.'}
    manifest['resources'].update({'atlas':'/research/data/atlas.json','atlas-graph':'/research/data/atlas-graph.json','cosmic-address':'/research/data/cosmic-address.json'})
    (data/'index.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    cosmic = cosmic_address_run()
    (data/'cosmic-address.json').write_text(json.dumps(cosmic,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    cosmic_page = '<p class="tag">Synthetic computational research · release candidate</p><h1>Cosmic Address Laboratory</h1><p>Can independent astronomical references constrain position and time? Explore a finite Bayesian demonstration of synthetic pulsar timing and periodic event matching. No ancient address, external signal or intentional connection to Giza is established.</p><div class="grid"><article class="panel"><h2>Position and clock</h2><p>81 discrete synthetic states; eight pulsars.</p></article><article class="panel"><h2>Celestial event</h2><p>36,525 candidate days; four idealized phase cycles.</p></article><article class="panel"><h2>Planetary orientation</h2><p>Without an independent rotational phase, longitude is unresolved.</p></article></div><h2>Reproducible output</h2><p><a href="/research/data/cosmic-address.json">Read the deterministic JSON experiment and limitations</a>. Candidate probability is conditional on the model; it is not a probability of ancient intent. The surface example deliberately supplies a phase consistent with Giza.</p><p><a href="https://github.com/AndrewLamSingapore/sky-tablet/blob/main/docs/GENESIS-COSMIC-ADDRESS.md">Method and reproduction</a> · <a href="https://github.com/AndrewLamSingapore/sky-tablet/blob/main/labs/observatory/cosmic_address.py">Python implementation</a></p>'
    (root/'cosmic-address.html').write_text(page('Cosmic Address Laboratory','cosmic-address.html',cosmic_page),encoding='utf-8')
    (root/'NOTICE.txt').write_text((LABS/'observatory'/'NOTICE').read_text(encoding='utf-8'),encoding='utf-8')
    hub = '''<p class="tag">Sky Tablet · Project Genesis</p><h1>Research in the open.</h1><p><a href="/research/atlas.html">Enter the Scientific Discovery Atlas</a> — seven programmes, 38 graph nodes and 32 attributed relationships. Initial evidence only.</p><p>Explore the evidence, test the numerical claims and follow the changing celestial pole. The sources, uncertainty and alternative explanations stay visible. No scientific discovery, ancient intent or commercial outcome is asserted.</p><div class="grid"><article class="panel"><p class="tag">Synthetic research extension</p><h2>Cosmic Address Laboratory</h2><p>Finite Bayesian pulse and event matching, competing keys and the Earth rotation ambiguity. No ancient code discovered.</p><a href="/research/cosmic-address.html">Inspect the experiment</a></article><article class="panel"><p class="tag">V1 · Evidence Intelligence</p><h2>Operation 43,200</h2><p>Five attributed sources, five claims, three unresolved hypotheses and a reproducible geometry experiment.</p><a href="/research/evidence.html">Inspect the research registry</a> · <a href="/#lab">Adjust the original calculator</a></article><article class="panel"><p class="tag">V2 · Knowledge Graph</p><h2>Follow the relationships</h2><p>The original graph preserves 20 nodes and 14 relationships as a reproducible V2 snapshot. Explore the expanded V6 atlas for all seven programmes.</p><a href="/research/graph.html">Explore the knowledge graph</a></article><article class="panel"><p class="tag">V3 · Observatory</p><h2>The changing north</h2><p>Explore 1,121 modelled epochs over 28,000 years. Fixed star coordinates are illustrative and not historical sky reconstructions.</p><a href="/research/observatory.html">Open the Observatory</a></article><article class="panel"><p class="tag">V4 · Research data</p><h2>Data you can inspect</h2><p>Public, machine-readable snapshots of the same Python research outputs; no hidden processing or private data.</p><a href="/research/api.html">Explore research data and API contract</a></article><article class="panel"><p class="tag">Cloud engineering</p><h2>Reproduce the work</h2><p>Python, SQLite, HTTP, graph traversal, numerical verification, container design and regression tests. Docker execution and Bicep compilation passed V5 engineering CI; Azure deployment and live ORQEVIA integration remain unverified.</p><a href="https://github.com/AndrewLamSingapore/sky-tablet/tree/main/labs">Engineering source</a> · <a href="https://github.com/AndrewLamSingapore/sky-tablet/blob/main/docs/GENESIS-CLOUD-V5.md">Cloud engineering, recovery and integration exercises</a><p>V5 includes a reproducible public-seed backup/restore exercise and a bounded deterministic research handoff. Cloud deployment and live orchestration are not established by these exercises.</p></article><article class="panel"><p class="tag">Education and collections</p><h2>Bring research to life</h2><p>Free digital reading edition, six learning modules, documentary treatment and transparent product qualification. No qualified physical products or checkout.</p><a href="/research/publication.html">Read Operation 43,200</a> · <a href="/research/academy.html">Take the course</a> · <a href="/research/documentary.html">Documentary treatment</a> · <a href="/research/collections.html">Product qualification</a> · <a href="/#experience">Cinematic heritage</a></article></div><p><a href="https://authority-engine-app.vercel.app/cinematic">Explore the wider professional journey</a></p>'''
    api = '''<p class="tag">Public data interface · V4</p><h1>Inspect the research data.</h1><p>The following static JSON resources are generated from the same Python research service. They are public read-only snapshots, not a hosted query server. The deployment candidate also includes a separate read-only query adapter; its availability depends on the hosting release. Search the evidence and graph in your browser; use the Observatory timeline for epoch changes.</p><ul><li><a href="/research/data/index.json">Data manifest</a></li><li><a href="/research/data/atlas.json">V6 research atlas</a></li><li><a href="/research/data/cosmic-address.json">Synthetic cosmic address experiment</a></li><li><a href="/research/data/atlas-graph.json">V6 expanded graph</a></li><li><a href="/research/data/claims.json">Claims and source references</a></li><li><a href="/research/data/graph.json">Knowledge graph</a></li><li><a href="/research/data/experiment.json">Operation 43,200 default experiment</a></li><li><a href="/research/data/observatory.json">Observatory benchmark epoch −2500</a></li></ul><h2>Research API contract</h2><p>The reusable Python HTTP service is intentionally loopback-only by default. Its source includes six routes and HTTP validation tests. The public data layer avoids server compute and exposes only reviewed public records. The public query adapter exposes the same bounded calculations if the hosting deployment accepts it. These links are live checks, not proof of successful deployment. Static snapshots remain available if the function is unavailable.</p><ul><li><a href="/api/research">Query adapter manifest</a></li><li><a href="/api/research?resource=claims&amp;q=Keenan">Search claims</a></li><li><a href="/api/research?resource=graph&amp;node=C01&amp;depth=2">Query graph neighbourhood</a></li><li><a href="/api/research?resource=experiment&amp;scale=43200">Run the numerical comparison</a></li><li><a href="/api/research?resource=observatory&amp;epoch=-2500">Calculate a celestial pole position</a></li></ul><p><a href="https://github.com/AndrewLamSingapore/sky-tablet/blob/genesis/evidence-intelligence-v2/docs/GENESIS-RESEARCH-API-V4.md">Read the API contract and reproducible commands</a>.</p>'''
    (root/'index.html').write_text(page('Research centre','index.html',hub),encoding='utf-8')
    (root/'api.html').write_text(page('Public data interface','api.html',api),encoding='utf-8')
    return root


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    generate(parser.parse_args().output)
