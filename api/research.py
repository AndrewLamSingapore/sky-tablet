"""Public read-only serverless projection; no credentials, private state or outbound calls."""
import json
import sys
from http.server import BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labs.api.server import ResearchService, RequestError

SERVICE = ResearchService()
RESOURCES = {'claims':'/v1/claims','graph':'/v1/graph','experiment':'/v1/experiment','observatory':'/v1/observatory','manifest':'/v1'}


def dispatch(target):
    if len(target)>2048:
        raise RequestError(414,'Request target too long')
    url=urlsplit(target)
    if url.scheme or url.netloc or url.fragment or url.path not in ('/api/research','/api/research.py'):
        raise RequestError(404,'Unknown route')
    params=parse_qs(url.query,keep_blank_values=True,strict_parsing=True,max_num_fields=5,errors='strict')
    if any(len(values)!=1 or len(values[0])>200 for values in params.values()):
        raise RequestError(400,'Repeated or oversized parameter')
    resource=params.pop('resource',['manifest'])[0]
    if resource not in RESOURCES:
        raise RequestError(404,'Unknown research resource')
    if resource=='manifest':
        if params:
            raise RequestError(400,'Manifest does not accept additional parameters')
        return {'version':1,'read_only':True,'resources':list(RESOURCES),'scope':'Public research only; no private or live ORQEVIA data','static_fallback':'/research/data/index.json'}
    query=urlencode(params,doseq=True)
    return SERVICE.dispatch(RESOURCES[resource]+('?' + query if query else ''))


class handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def reply(self,status,payload,head=False):
        body=json.dumps(payload,ensure_ascii=False,allow_nan=False).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type','application/json; charset=utf-8')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Cache-Control','public, max-age=60' if status==200 else 'no-store')
        self.send_header('Content-Length',str(len(body)))
        if status==405:
            self.send_header('Allow','GET, HEAD')
        self.end_headers()
        if not head:
            self.wfile.write(body)
    def read_request(self,head=False):
        try:
            if self.headers.get('Transfer-Encoding') or self.headers.get('Content-Length','0')!='0':
                raise RequestError(400,'Request body not supported')
            self.reply(200,dispatch(self.path),head)
        except RequestError as e:
            self.reply(e.status,{'error':e.message},head)
        except (ValueError,OverflowError):
            self.reply(400,{'error':'Invalid research input'},head)
    def do_GET(self): self.read_request()
    def do_HEAD(self): self.read_request(True)
    def reject(self): self.reply(405,{'error':'Read-only public service'})
    do_POST=do_PUT=do_PATCH=do_DELETE=do_OPTIONS=do_TRACE=do_CONNECT=reject
