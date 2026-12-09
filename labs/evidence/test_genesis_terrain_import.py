import unittest, math, hashlib
from genesis_terrain_import import *
S=(27360,27362,11280,11282,1)
def fixture(values=None):
    y,x=axes(S);values=values or [-10,2,5,-10,-4,5,-10,5,5]
    return ('latitude,longitude,z\ndegrees_north,degrees_east,m\n'+'\n'.join(f'{a:.9f},{b:.9f},{v}' for (a,b),v in zip(((a,b) for a in y for b in x),values))+'\n').encode()
class TerrainTests(unittest.TestCase):
    def test_region(self):
        y,x=axes(REGION);self.assertEqual((len(y),len(x)),(71,101));self.assertAlmostEqual(y[1]-y[0],.1)
    def test_url(self): self.assertIn('z%5B27360:24:29040%5D',request_url())
    def test_invalid_specs(self):
        for s in [(0,43200,0,1,1),(0,1000,0,1000,1),(0,3,0,3,2),(True,2,0,2,1)]:
            with self.subTest(s=s),self.assertRaises(ValueError):axes(s)
    def test_parse(self): self.assertEqual(parse(fixture(),S)['grid'][1],[-10,-4,5])
    def test_hash(self): self.assertEqual(parse(fixture(),S)['sha256'],hashlib.sha256(fixture()).hexdigest())
    def test_incomplete(self):
        with self.assertRaises(ValueError):parse(fixture().rsplit(b'\n',2)[0]+b'\n',S)
    def test_extra(self):
        with self.assertRaises(ValueError):parse(fixture()+b'0,0,0\n',S)
    def test_position(self):
        with self.assertRaises(ValueError):parse(fixture().replace(b'24.002083333',b'24.102083333',1),S)
    def test_invalid_z(self):
        for z in ['NaN','inf',99999]:
            with self.subTest(z=z),self.assertRaises(ValueError):parse(fixture([z]+[0]*8),S)
    def test_header(self):
        with self.assertRaises(ValueError):parse(fixture().replace(b'longitude,z',b'longitude,depth'),S)
    def test_units(self):
        with self.assertRaises(ValueError):parse(fixture().replace(b'degrees_east,m',b'degrees_east,ft'),S)
    def test_no_datum_promotion(self):
        with self.assertRaises(ValueError):analyse(fixture(),[[0,0]],[0],S,'authenticated')
    def test_result(self):
        r=analyse(fixture(),[[0,0]],[0],S);self.assertEqual(r['scenarios'][0]['connected_samples'],4);self.assertFalse(r['scientifically_validated']);self.assertFalse(r['publication_authorized'])
    def test_seed(self):
        with self.assertRaises(ValueError):analyse(fixture(),[[1,1]],[0],S)
    def test_area(self): self.assertGreater(cell_area(0,.1),cell_area(60,.1));self.assertAlmostEqual(cell_area(0,.1)/cell_area(60,.1),2,places=10)
    def test_levels(self):
        with self.assertRaises(ValueError):analyse(fixture(),[[0,0]],[float('nan')],S)
if __name__=='__main__':unittest.main()
