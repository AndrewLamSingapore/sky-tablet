import math
import unittest
from model import pole, evaluate, star_vector, separation, MIN_EPOCH, MAX_EPOCH

class PoleTests(unittest.TestCase):
    def test_erfa_fixture(self):
        expected=(-0.3586652560237326659,-0.1996978910771128475,0.9118552442250819624)
        for actual, target in zip(pole(-2500),expected): self.assertAlmostEqual(actual,target,delta=1e-14)
    def test_j2000(self):
        self.assertLess(math.hypot(*pole(2000)[:2]),1e-10)
    def test_unit_vector(self):
        for epoch in range(MIN_EPOCH,MAX_EPOCH+1,100): self.assertAlmostEqual(math.hypot(*pole(epoch)),1,places=13)
    def test_invalid_epoch(self):
        for epoch in (MIN_EPOCH-1,MAX_EPOCH+1,float('nan'),float('inf')):
            with self.assertRaises(ValueError): pole(epoch)
    def test_stars(self):
        for name in ('Polaris','Thuban','Vega'): self.assertAlmostEqual(math.hypot(*star_vector(name)),1,places=13)
    def test_separation(self):
        self.assertAlmostEqual(separation((1,0,0),(0,1,0)),90)
        self.assertAlmostEqual(separation((1,0,0),(-1,0,0)),180)
        self.assertEqual(separation((1,0,0),(1,0,0)),0)
    def test_epoch_examples(self):
        for epoch,name in [(2000,'Polaris'),(-2799,'Thuban'),(14000,'Vega')]: self.assertEqual(evaluate(epoch)['closest_of_three'],name)

if __name__=='__main__': unittest.main()
