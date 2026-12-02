import http.client
import importlib.util
import json
import threading
import unittest
from http.server import HTTPServer
from pathlib import Path

spec=importlib.util.spec_from_file_location('genesis_public_endpoint',Path(__file__).resolve().parents[2]/'api/research.py')
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class PublicEndpointTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server=HTTPServer(('127.0.0.1',0),module.handler)
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True)
        cls.thread.start()
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown(); cls.thread.join(); cls.server.server_close()
    def request(self,path,method='GET'):
        c=http.client.HTTPConnection('127.0.0.1',self.server.server_port,timeout=3)
        try:
            c.request(method,path); r=c.getresponse(); body=r.read()
            return r.status, json.loads(body) if body else None
        finally: c.close()
    def test_public_manifest(self):
        status,body=self.request('/api/research'); self.assertEqual(status,200); self.assertTrue(body['read_only'])
    def test_claim_graph(self):
        self.assertEqual(self.request('/api/research?resource=claims&q=Keenan')[1]['count'],1)
        self.assertEqual(len(self.request('/api/research?resource=graph&node=C01&depth=1')[1]['nodes']),4)
    def test_experiment_observatory(self):
        self.assertEqual(self.request('/api/research?resource=experiment&scale=43200')[1]['scaled_height_km'],6328.8)
        self.assertAlmostEqual(self.request('/api/research?resource=observatory&epoch=-2500')[1]['pole_j2000'][0],-.3586652560237326659,delta=1e-14)
    def test_invalid(self):
        for q,status in [('resource=secret',404),('resource=claims&resource=graph',400),('resource=experiment&scale=nan',400),('resource=graph&node=C01&depth=4',400),('resource=manifest&q=x',400),('resource=claims&q='+('x'*201),400)]:
            self.assertEqual(self.request('/api/research?'+q)[0],status)
    def test_methods(self):
        for method in ('POST','PUT','DELETE','PATCH','OPTIONS','TRACE','CONNECT'):
            self.assertEqual(self.request('/api/research',method)[0],405)
        self.assertEqual(self.request('/api/research','HEAD'),(200,None))

if __name__=='__main__': unittest.main()
