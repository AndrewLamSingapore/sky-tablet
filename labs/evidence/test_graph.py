import sqlite3
import unittest
from registry import build
from graph import project, find, neighbourhood

class GraphTests(unittest.TestCase):
    def setUp(self):
        self.db = build(sqlite3.connect(':memory:'))
        self.graph = project(self.db)
    def tearDown(self): self.db.close()
    def test_counts(self):
        self.assertEqual(len(self.graph['nodes']), 20)
        self.assertEqual(len(self.graph['edges']), 14)
    def test_provenance(self):
        self.assertIn({'from':'S01','to':'C01','role':'source_for','note':'Attribution, not independent confirmation.'}, self.graph['edges'])
        self.assertIn('not causal', self.graph['limitation'])
    def test_planned_is_empty(self):
        self.assertEqual(len(neighbourhood(self.graph,'P03',3)['nodes']),1)
    def test_search(self):
        self.assertEqual({n['id'] for n in find(self.graph,'Keenan')},{'S01','C01'})
        self.assertEqual(find(self.graph,'<script>'),[])
    def test_neighbourhood(self):
        self.assertEqual({n['id'] for n in neighbourhood(self.graph,'C01',1)['nodes']},{'C01','S01','H01','H03'})
        self.assertEqual(len(neighbourhood(self.graph,'C01',0)['edges']),0)
    def test_reject(self):
        for node,depth in [('missing',1),('C01',4),('C01',-1)]:
            with self.assertRaises(ValueError): neighbourhood(self.graph,node,depth)

if __name__ == '__main__': unittest.main()
