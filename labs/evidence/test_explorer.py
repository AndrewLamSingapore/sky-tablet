import json
import sqlite3
import unittest
from graph import project
from registry import build
from explorer import render

class ExplorerTests(unittest.TestCase):
    def test_safe_embedded_graph(self):
        with sqlite3.connect(':memory:') as db:
            g=project(build(db))
        g['nodes'][0]['label']='</script><img src=x onerror=alert(1)>'
        page=render(g)
        self.assertNotIn('</script><img',page)
        data=page.split('id="data">',1)[1].split('</script>',1)[0]
        self.assertEqual(json.loads(data),g)
    def test_controls(self):
        with sqlite3.connect(':memory:') as db: page=render(project(build(db)))
        for marker in ['id="query"','id="kind"','id="graph"','role="status"','Six programmes are empty']:
            self.assertIn(marker,page)
        self.assertNotIn('fetch(',page)

if __name__=='__main__': unittest.main()
