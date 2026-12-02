import http.client
import json
import threading
import unittest
from server import make_server

class ApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = make_server(0)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.thread.join()
        cls.server.server_close()
    def request(self, path, method='GET', headers=None):
        c = http.client.HTTPConnection('127.0.0.1', self.server.server_port, timeout=3)
        try:
            c.request(method, path, headers=headers or {})
            r = c.getresponse(); body = r.read()
            return r.status, dict(r.getheaders()), json.loads(body) if body else None
        finally: c.close()
    def test_health(self):
        status, h, d = self.request('/health')
        self.assertEqual(status,200); self.assertEqual(d['status'],'ok'); self.assertEqual(h['Cache-Control'],'no-store')
    def test_manifest(self):
        self.assertTrue(self.request('/v1')[2]['read_only'])
    def test_claims(self):
        d=self.request('/v1/claims?q=Keenan')[2]; self.assertEqual([c['id'] for c in d['claims']],['C01'])
        self.assertEqual(self.request('/v1/claims?q=%27%20OR%201%3D1')[2]['count'],0)
    def test_graph(self):
        d=self.request('/v1/graph')[2]; self.assertEqual((len(d['nodes']),len(d['edges'])),(20,14))
        d=self.request('/v1/graph?node=C01&depth=1')[2]; self.assertEqual({n['id'] for n in d['nodes']},{'C01','S01','H01','H03'})
    def test_filtered_edges(self):
        d=self.request('/v1/graph?q=Keenan')[2]; self.assertEqual(len(d['nodes']),2); self.assertEqual(len(d['edges']),1)
    def test_experiment(self):
        d=self.request('/v1/experiment?scale=43200')[2]; self.assertAlmostEqual(d['scaled_height_km'],6328.8); self.assertAlmostEqual(d['scaled_perimeter_km'],39795.84)
    def test_observatory(self):
        d=self.request('/v1/observatory?epoch=-2500')[2]; self.assertAlmostEqual(d['pole_j2000'][0],-.3586652560237326659,delta=1e-14); self.assertIn('No proper motion',d['limitation'])
    def test_invalid(self):
        for path in ('/v1/experiment?scale=nan','/v1/experiment?height=0','/v1/observatory?epoch=16001','/v1/graph?node=C01&depth=4','/v1/graph?depth=1','/v1/claims?q=x&q=y','/v1/claims?unknown=x','/v1/claims?q='+('x'*201),'/v1/claims?broken'):
            with self.subTest(path=path): self.assertEqual(self.request(path)[0],400)
    def test_not_found(self):
        self.assertEqual(self.request('/v1/graph?node=missing')[0],404); self.assertEqual(self.request('/unknown')[0],404)
    def test_methods(self):
        for method in ('POST','PUT','PATCH','DELETE','OPTIONS','TRACE','CONNECT'):
            self.assertEqual(self.request('/v1/claims',method)[0],405)
        self.assertEqual(self.request('/v1/claims')[2]['count'],5)
    def test_host_and_origin(self):
        self.assertEqual(self.request('/health',headers={'Host':'example.com'})[0],403)
        self.assertEqual(self.request('/health',headers={'Origin':'https://example.com'})[0],400)
        self.assertEqual(self.request('/health',headers={'Content-Length':'2'})[0],400)
    def test_head(self):
        status,h,body=self.request('/health','HEAD'); self.assertEqual(status,200); self.assertIsNone(body); self.assertGreater(int(h['Content-Length']),0)
    def test_target_limit(self):
        self.assertEqual(self.request('/v1/claims?q='+('x'*2048))[0],414)

if __name__ == '__main__': unittest.main()
