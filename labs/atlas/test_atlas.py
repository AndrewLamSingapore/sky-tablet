import copy
import json
import tempfile
import unittest
from pathlib import Path
from atlas import load, expanded_graph, atlas_content

class AtlasTests(unittest.TestCase):
    def test_coverage(self):
        a=load(); self.assertEqual(len(a['records']),6)
        self.assertEqual({x['programme'] for x in a['records']},{'P01','P03','P04','P05','P06','P07'})
    def test_expansion(self):
        g=expanded_graph(); self.assertEqual((len(g['nodes']),len(g['edges'])),(38,32))
        self.assertEqual(g['version'],3)
        self.assertEqual(len({n['id'] for n in g['nodes']}),38)
        self.assertTrue(all('planned' not in n.get('status','') for n in g['nodes'] if n['kind']=='programme'))
        self.assertIn('no causal inference',g['limitation'])
    def test_preserve_original(self):
        from atlas import build, project, closing, sqlite3
        with closing(build(sqlite3.connect(':memory:'))) as db: old=project(db)
        g=expanded_graph(); ids={n['id'] for n in g['nodes']}
        self.assertTrue(all(n['id'] in ids for n in old['nodes']))
        self.assertTrue(all(e in g['edges'] for e in old['edges']))
    def test_reject_malformed(self):
        for field,value in [('url','javascript:alert(1)'),('programme','P02'),('limitation','')]:
            a=load(); a['records'][0][field]=value
            with tempfile.TemporaryDirectory() as d:
                p=Path(d)/'seed.json';p.write_text(json.dumps(a))
                with self.assertRaises(ValueError):load(p)
    def test_escape(self):
        a=copy.deepcopy(load());a['records'][0]['statement']='<img src=x onerror=alert(1)>'
        self.assertIn('&lt;img',atlas_content(a));self.assertNotIn('<img src=x',atlas_content(a))
    def test_links_and_limits(self):
        s=atlas_content()
        for r in load()['records']:
            self.assertIn(r['url'],s)
        self.assertIn('not independently reviewed discoveries',s)
        self.assertIn('/research/atlas-graph.html',s)
if __name__=='__main__': unittest.main()
