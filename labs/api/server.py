"""Local, read-only Genesis research HTTP service. Not a production server."""
import argparse
import json
import math
import sqlite3
import sys
from contextlib import closing
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

LABS = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(LABS / 'evidence'), str(LABS / 'observatory')]
from registry import build, search, experiment
from graph import project, find, neighbourhood
from model import evaluate

VERSION = '1.0.0'
LIMITS = 'Exploratory evidence, not proof of ancient intent or independent scientific validation.'
ASTRO_LIMITS = 'Mean celestial pole; three fixed J2000 stars only. No proper motion, nutation or local horizon reconstruction.'
ROUTES = {'/health': (), '/v1': (), '/v1/claims': ('q',), '/v1/graph': ('node', 'depth', 'q'), '/v1/experiment': ('height', 'side', 'scale'), '/v1/observatory': ('epoch',)}

class RequestError(Exception):
    def __init__(self, status, message):
        self.status, self.message = status, message

class ResearchService:
    def __init__(self):
        with closing(build(sqlite3.connect(':memory:'))) as db:
            if db.execute('PRAGMA integrity_check').fetchone()[0] != 'ok' or db.execute('PRAGMA foreign_key_check').fetchone():
                raise RuntimeError('Invalid evidence snapshot')
            self.graph = project(db)
            self.claims = search(db)

    def dispatch(self, target):
        if len(target) > 2048:
            raise RequestError(414, 'Request target too long')
        url = urlsplit(target)
        if url.scheme or url.netloc or url.fragment:
            raise RequestError(400, 'Use a relative request path')
        if url.path not in ROUTES:
            raise RequestError(404, 'Unknown route')
        params = parse_qs(url.query, keep_blank_values=True, max_num_fields=4, strict_parsing=True, errors='strict')
        if any(k not in ROUTES[url.path] or len(v) != 1 or len(v[0]) > 200 for k, v in params.items()):
            raise RequestError(400, 'Unknown, repeated or oversized parameter')
        p = {k: v[0] for k, v in params.items()}
        def number(key, default):
            value = float(p.get(key, default))
            if not math.isfinite(value):
                raise ValueError('Nonfinite number')
            return value
        if url.path == '/health':
            return {'status': 'ok', 'scope': 'local loaded research snapshot', 'api_version': VERSION}
        if url.path == '/v1':
            return {'api_version': VERSION, 'read_only': True, 'routes': ROUTES, 'limitation': LIMITS, 'astronomy_limitation': ASTRO_LIMITS}
        if url.path == '/v1/claims':
            q = p.get('q', '').casefold()
            rows = [r for r in self.claims if q in json.dumps(r, ensure_ascii=False).casefold()]
            return {'count': len(rows), 'claims': rows, 'limitation': LIMITS}
        if url.path == '/v1/graph':
            g = self.graph
            if 'depth' in p and 'node' not in p:
                raise RequestError(400, 'Depth requires node')
            if 'node' in p:
                if p['node'] not in {n['id'] for n in g['nodes']}:
                    raise RequestError(404, 'Unknown graph node')
                g = neighbourhood(g, p['node'], int(p.get('depth', '1')))
            if 'q' in p:
                nodes = find(g, p['q'])
                ids = {n['id'] for n in nodes}
                g = {**g, 'nodes': nodes, 'edges': [e for e in g['edges'] if e['from'] in ids and e['to'] in ids]}
            return g
        if url.path == '/v1/experiment':
            return experiment(number('height', 146.5), number('side', 230.3), number('scale', 43200))
        return {**evaluate(number('epoch', 2000)), 'limitation': ASTRO_LIMITS}

class Handler(BaseHTTPRequestHandler):
    server_version = 'GenesisLab/1.0'
    sys_version = ''
    timeout = 3

    def log_message(self, format, *args):
        pass  # Do not retain search terms or visitor identifiers.

    def reply(self, status, data, head=False):
        body = json.dumps(data, ensure_ascii=False, allow_nan=False).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Connection', 'close')
        if status == 405:
            self.send_header('Allow', 'GET, HEAD')
        self.end_headers()
        if not head:
            self.wfile.write(body)
        self.close_connection = True

    def handle_read(self, head=False):
        hosts = {f'localhost:{self.server.server_port}', f'127.0.0.1:{self.server.server_port}', 'localhost', '127.0.0.1'}
        try:
            if self.headers.get_all('Host') is None or len(self.headers.get_all('Host')) != 1 or self.headers['Host'].lower() not in hosts:
                raise RequestError(403, 'Local Host required')
            if self.headers.get('Origin') or self.headers.get('Transfer-Encoding') or self.headers.get('Content-Length', '0') != '0':
                raise RequestError(400, 'Cross-origin or request body not supported')
            data = self.server.research.dispatch(self.path)
            self.reply(200, data, head)
        except RequestError as exc:
            self.reply(exc.status, {'error': exc.message}, head)
        except (ValueError, OverflowError):
            self.reply(400, {'error': 'Invalid research input'}, head)

    def do_GET(self): self.handle_read()
    def do_HEAD(self): self.handle_read(True)
    def reject(self): self.reply(405, {'error': 'Read-only service'})
    do_POST = do_PUT = do_PATCH = do_DELETE = do_OPTIONS = do_TRACE = do_CONNECT = reject


def make_server(port=8765, container=False):
    service = ResearchService()
    server = HTTPServer(('0.0.0.0' if container else '127.0.0.1', port), Handler)
    server.research = service
    return server

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--port', type=int, default=8765)
    p.add_argument('--container', action='store_true', help='Only for isolated container with loopback-published port')
    args = p.parse_args()
    with make_server(args.port, args.container) as server:
        print(f'Genesis research API on port {server.server_port}; local lab only', flush=True)
        try: server.serve_forever()
        except KeyboardInterrupt: pass
