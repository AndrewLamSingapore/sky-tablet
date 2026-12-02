import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from operations import recovery, digest, handoff, inspect, RequestError

class OperationsTests(unittest.TestCase):
    def test_recovery(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'drill'; result=recovery(path)
            self.assertEqual((result['nodes'],result['edges']),(20,14))
            self.assertEqual(result['backup_sha256'],digest(path/'backup.sqlite'))
            self.assertEqual(result,json.loads((path/'receipt.json').read_text()))
            with sqlite3.connect(path/'restored.sqlite') as db:
                self.assertEqual(inspect(db)['graph_sha256'],result['graph_sha256'])
    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'drill'; p.mkdir(); sentinel=p/'keep'; sentinel.write_text('keep')
            with self.assertRaises(FileExistsError): recovery(p)
            self.assertEqual(sentinel.read_text(),'keep')
    def test_invalid_database(self):
        with sqlite3.connect(':memory:') as db:
            with self.assertRaises(sqlite3.Error): inspect(db)
    def test_handoff(self):
        r=handoff({'version':1,'resource':'claims','params':{'q':'Keenan'}})
        self.assertEqual(r['result']['count'],1); self.assertEqual(r['owner'],'sky-tablet')
        self.assertIn('Not a live ORQEVIA',r['limitation'])
    def test_deterministic(self):
        request={'version':1,'resource':'observatory','params':{'epoch':'-2500'}}
        self.assertEqual(handoff(request),handoff(request))
        self.assertAlmostEqual(handoff(request)['result']['pole_j2000'][0],-.3586652560237326659,delta=1e-14)
    def test_reject_envelopes(self):
        for request in ({}, {'version':True,'resource':'claims','params':{}}, {'version':1,'resource':'https://example.com','params':{}}, {'version':1,'resource':'claims','params':{'q':'x'*201}}, {'version':1,'resource':'claims','params':{},'permission':'admin'}):
            with self.subTest(request=request),self.assertRaises(ValueError): handoff(request)
    def test_reject_invalid_query(self):
        with self.assertRaises(RequestError): handoff({'version':1,'resource':'claims','params':{'unknown':'x'}})
        with self.assertRaises(ValueError): handoff({'version':1,'resource':'observatory','params':{'epoch':'nan'}})

if __name__=='__main__': unittest.main()
