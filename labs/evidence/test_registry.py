import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from registry import build, search, experiment, render, ROOT

class RegistryTests(unittest.TestCase):
    def setUp(self): self.db=build(sqlite3.connect(':memory:'))
    def tearDown(self): self.db.close()
    def test_counts(self):
        self.assertEqual(len(search(self.db)),5)
        self.assertEqual(self.db.execute('select count(*) from hypothesis').fetchone()[0],3)
        self.assertEqual(self.db.execute('select count(*) from relation').fetchone()[0],6)
    def test_search(self):
        self.assertEqual([r['id'] for r in search(self.db,'Keenan')],['C01'])
        self.assertEqual(search(self.db,"' OR 1=1 --"),[])
    def test_reference_integrity(self):
        with self.assertRaises(sqlite3.IntegrityError): self.db.execute("insert into relation values ('missing','H01','context','test')")
    def test_experiment(self):
        r=experiment(); self.assertAlmostEqual(r['scaled_height_km'],6328.8); self.assertAlmostEqual(r['scaled_perimeter_km'],39795.84)
        self.assertGreater(r['radius_error_pct'],0); self.assertGreater(r['perimeter_error_pct'],0)
    def test_invalid(self):
        for v in (0,-1,float('nan'),float('inf'),1e308):
            with self.subTest(v=v),self.assertRaises(ValueError): experiment(scale=v)
        with self.assertRaises(ValueError): experiment(height=5e-324)
    def test_report(self):
        s=render(self.db); self.assertIn('Operation 43,200',s); self.assertIn('H03',s); self.assertIn('not peer-reviewed findings',s)
    def test_escape(self):
        self.db.execute("update claim set statement=? where id='C01'",('<img src=x onerror=alert(1)>',))
        self.assertIn('&lt;img',render(self.db)); self.assertNotIn('<img src=x',render(self.db))

if __name__=='__main__': unittest.main()
