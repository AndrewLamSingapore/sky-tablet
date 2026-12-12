"""Genesis Evidence Intelligence V1: offline, versioned research registry."""
import argparse
import html
import json
import math
import os
import sqlite3
from pathlib import Path

from importlib.metadata import PackageNotFoundError, version


def _load_shared_validator():
    # A deployment must deliberately opt in after installing the hash-pinned
    # wheel. An ambient package with the same version does not enable adoption.
    if os.getenv('SKY_TABLET_LAM_CORE_ENABLED') != '1':
        return None
    try:
        installed = version('lam-core')
    except PackageNotFoundError:
        return None
    if installed != '0.1.0':
        return None
    from lam_core import require_nonblank
    return require_nonblank


_shared_require_nonblank = _load_shared_validator()


def _require_registry_text(value):
    # Keep the existing standalone, standard-library-only execution path.
    if _shared_require_nonblank is None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError('Empty or invalid field')
    else:
        try:
            _shared_require_nonblank(value)
        except ValueError:
            raise ValueError('Empty or invalid field') from None

ROOT = Path(__file__).resolve().parent
SCHEMA = '''
PRAGMA foreign_keys=ON;
CREATE TABLE source(id TEXT PRIMARY KEY, title TEXT NOT NULL, url TEXT NOT NULL, kind TEXT NOT NULL, scope TEXT NOT NULL);
CREATE TABLE claim(id TEXT PRIMARY KEY, statement TEXT NOT NULL, source_id TEXT NOT NULL REFERENCES source(id), locator TEXT NOT NULL, evidence_type TEXT NOT NULL, uncertainty TEXT NOT NULL, review TEXT NOT NULL);
CREATE TABLE hypothesis(id TEXT PRIMARY KEY, statement TEXT NOT NULL, test TEXT NOT NULL, status TEXT NOT NULL);
CREATE TABLE relation(claim_id TEXT NOT NULL REFERENCES claim(id), hypothesis_id TEXT NOT NULL REFERENCES hypothesis(id), role TEXT NOT NULL CHECK(role IN ('motivates','alternative','context','limitation')), note TEXT NOT NULL, PRIMARY KEY(claim_id,hypothesis_id,role));
'''

def build(db, seed=ROOT/'seed.json'):
    data=json.loads(Path(seed).read_text(encoding='utf-8'))
    if data['version'] != 1: raise ValueError('Unsupported seed version')
    db.executescript(SCHEMA)
    with db:
        for table, keys in [('source',('id','title','url','kind','scope')),('claim',('id','statement','source_id','locator','evidence_type','uncertainty','review')),('hypothesis',('id','statement','test','status')),('relation',('claim_id','hypothesis_id','role','note'))]:
            rows=data[table]
            for row in rows:
                for k in keys:
                    _require_registry_text(row[k])
            db.executemany(f'INSERT INTO {table} VALUES ({",".join("?" for _ in keys)})',([row[k] for k in keys] for row in rows))
    db.row_factory=sqlite3.Row
    return db

def search(db, query=''):
    return [dict(r) for r in db.execute('''SELECT c.*,s.title,s.url,s.kind,s.scope FROM claim c JOIN source s ON c.source_id=s.id WHERE instr(lower(c.statement||' '||c.id||' '||s.title||' '||c.evidence_type),lower(?))>0 OR ?='' ORDER BY c.id''',(query,query))]

def experiment(height=146.5,side=230.3,scale=43200):
    if not all(math.isfinite(x) and x>0 for x in (height,side,scale)): raise ValueError('Inputs must be finite positive numbers')
    polar=6356.752; equatorial=2*math.pi*6378.137
    r=height*scale/1000; c=4*side*scale/1000
    if height/1000 == 0 or 4*side/1000 == 0: raise ValueError('Input too small')
    scales=(polar/(height/1000),equatorial/(4*side/1000))
    if not all(math.isfinite(x) and x>0 for x in (r,c,*scales)): raise ValueError('Numeric range exceeded')
    return {'height_m':height,'base_side_m':side,'scale':scale,'scaled_height_km':r,'scaled_perimeter_km':c,'reference_polar_km':polar,'reference_equatorial_km':equatorial,'radius_error_pct':abs(r/polar-1)*100,'perimeter_error_pct':abs(c/equatorial-1)*100,'radius_exact_scale':scales[0],'perimeter_exact_scale':scales[1],'interpretation':'Exploratory numerical comparison only; no inference of intention, lost civilisation or statistical significance.'}

def render(db):
    e=lambda x:html.escape(str(x),quote=True)
    rows=search(db)
    cards=''.join(f'<article><h2>{e(r["id"])} · {e(r["evidence_type"])}</h2><p>{e(r["statement"])}</p><p>Source: <a href="{e(r["url"])}">{e(r["title"])}</a> · {e(r["locator"])} · {e(r["scope"])}</p><p>Limits: {e(r["uncertainty"])} · Review: {e(r["review"])}</p></article>' for r in rows if r['url'].startswith('https://'))
    hypotheses=''.join(f'<article><h2>{e(r["id"])}</h2><p>{e(r["statement"])}</p><p>Test: {e(r["test"])}</p><p>{e(r["status"])}</p></article>' for r in db.execute('SELECT * FROM hypothesis ORDER BY id'))
    links=''.join(f'<li>{e(r["claim_id"])} → {e(r["hypothesis_id"])}: {e(r["role"])} — {e(r["note"])}</li>' for r in db.execute('SELECT * FROM relation ORDER BY claim_id,hypothesis_id'))
    result=experiment(); table=''.join(f'<tr><th scope="row">{e(k.replace("_"," "))}</th><td>{e(f"{v:.5f}" if isinstance(v,float) else v)}</td></tr>' for k,v in result.items())
    return '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Genesis Evidence Intelligence V1</title><style>body{font:1rem/1.6 system-ui;background:#101923;color:#ede7d8;max-width:860px;margin:auto;padding:1.5rem}a{color:#e6cb90}article{border:1px solid #56616a;padding:1rem;margin:1rem 0;border-radius:8px}table{border-collapse:collapse;width:100%}th,td{text-align:left;padding:.5rem;border-bottom:1px solid #56616a;overflow-wrap:anywhere}input{max-width:100%;padding:.6rem}h1,h2{line-height:1.2}</style><header><p>SKY TABLET · RESEARCH / CLOUD ENGINEERING</p><h1>Operation 43,200</h1><p>Local evidence preview · exploratory research, not peer-reviewed findings.</p></header><main><h2>Numerical experiment</h2><table>'+table+'</table><h2>Competing hypotheses</h2>'+hypotheses+'<h2>Evidence registry</h2><label for="q">Filter records</label> <input id="q" type="search"><div id="records">'+cards+'</div><h2>Evidence relationships</h2><ul>'+links+'</ul></main><script>const q=document.getElementById("q");q.addEventListener("input",()=>{for(const a of document.querySelectorAll("#records article")){a.hidden=!a.textContent.toLowerCase().includes(q.value.toLowerCase())}})</script></html>'

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--seed',type=Path,default=ROOT/'seed.json'); sub=p.add_subparsers(dest='command',required=True)
    i=sub.add_parser('init'); i.add_argument('database',type=Path)
    s=sub.add_parser('search'); s.add_argument('database',type=Path); s.add_argument('query',nargs='?',default='')
    x=sub.add_parser('experiment'); x.add_argument('--height',type=float,default=146.5); x.add_argument('--side',type=float,default=230.3); x.add_argument('--scale',type=float,default=43200)
    h=sub.add_parser('report'); h.add_argument('database',type=Path); h.add_argument('output',type=Path)
    a=p.parse_args()
    try:
        if a.command=='init':
            with a.database.open('xb'): pass
            try:
                with sqlite3.connect(a.database) as db: build(db,a.seed)
            except Exception:
                a.database.unlink(); raise
            print(a.database)
        elif a.command=='experiment': print(json.dumps(experiment(a.height,a.side,a.scale),indent=2,allow_nan=False))
        else:
            with sqlite3.connect(a.database.resolve().as_uri()+'?mode=ro',uri=True) as db:
                db.row_factory=sqlite3.Row
                if a.command=='search': print(json.dumps(search(db,a.query),indent=2,ensure_ascii=False))
                else:
                    with a.output.open('x',encoding='utf-8') as f: f.write(render(db))
    except (ValueError,OSError,sqlite3.Error,KeyError) as exc: p.error(str(exc))

if __name__=='__main__': main()
