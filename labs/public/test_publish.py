import json
import tempfile
import unittest
from pathlib import Path
from publish import generate

class PublishTests(unittest.TestCase):
    def test_public_manifest_and_integrity(self):
        with tempfile.TemporaryDirectory() as directory:
            root=generate(directory)
            self.assertEqual({p.name for p in root.iterdir()},{'index.html','evidence.html','graph.html','observatory.html','api.html','atlas.html','atlas-graph.html','publication.html','academy.html','documentary.html','collections.html','cosmic-address.html','data','NOTICE.txt'})
            graph=json.loads((root/'data/graph.json').read_text())
            self.assertEqual((len(graph['nodes']),len(graph['edges'])),(20,14))
            expanded=json.loads((root/'data/atlas-graph.json').read_text())
            self.assertEqual((len(expanded['nodes']),len(expanded['edges'])),(38,32))
            self.assertEqual(len(json.loads((root/'data/atlas.json').read_text())['records']),6)
            for name in ('publication','academy','documentary','collections'):
                self.assertIn(f'/research/{name}.html',(root/'index.html').read_text())
            cosmic=json.loads((root/'data/cosmic-address.json').read_text())
            self.assertTrue(cosmic['synthetic_only'])
            self.assertEqual(cosmic['pulse']['candidate_count'],81)
            self.assertEqual(cosmic['event']['candidate_count'],36525)
            self.assertIsNone(cosmic['surface_example']['without_phase'])
            self.assertIn('/research/cosmic-address.html',(root/'index.html').read_text())
            self.assertEqual(json.loads((root/'data/index.json').read_text())['resources']['cosmic-address'],'/research/data/cosmic-address.json')
            self.assertIn('Discovery Atlas',(root/'index.html').read_text())
            self.assertEqual(json.loads((root/'data/claims.json').read_text())['count'],5)
            self.assertEqual(json.loads((root/'data/experiment.json').read_text())['scaled_height_km'],6328.8)
            self.assertIn('No proper motion',json.loads((root/'data/observatory.json').read_text())['limitation'])
            self.assertEqual(json.loads((root/'data/index.json').read_text())['mode'],'public static snapshots')
    def test_navigation_and_boundaries(self):
        with tempfile.TemporaryDirectory() as directory:
            root=generate(directory)
            for file in root.glob('*.html'):
                s=file.read_text()
                self.assertIn('/research/index.html',s)
                self.assertIn('rel="canonical"',s)
            self.assertIn('not a hosted query server',(root/'api.html').read_text())
            self.assertIn('All rights reserved',(root/'NOTICE.txt').read_text())
            self.assertFalse(list(root.rglob('*.sqlite')))
            self.assertFalse(list(root.rglob('*.py')))

if __name__=='__main__': unittest.main()
