import unittest, random
from collections import deque
from genesis_palaeogeography import analyse,sill_levels

GRID=[[-10,5,5,5],[-10,5,-4,5],[-10,2,-4,5],[-10,5,5,5]]
SEEDS=[(0,0)]

class TerrainTests(unittest.TestCase):
    def test_isolated_depression(self):
        r=analyse(GRID,SEEDS,0)['scenarios'][1]
        self.assertEqual((r['below_threshold_cells'],r['ocean_connected_cells'],r['isolated_low_cells']),(6,4,2))
    def test_sill_threshold(self):self.assertEqual(sill_levels(GRID,SEEDS)[1][2],2)
    def test_sill_equality(self):self.assertEqual(analyse(GRID,SEEDS,2)['scenarios'][1]['ocean_connected_cells'],7)
    def test_dry_seed(self):self.assertEqual(analyse(GRID,SEEDS,-11)['scenarios'][1]['ocean_connected_cells'],0)
    def test_all_wet(self):self.assertEqual(analyse(GRID,SEEDS,5)['scenarios'][1]['ocean_connected_cells'],16)
    def test_unknown_barrier(self):self.assertIsNone(sill_levels([[-1,None,-2]],[(0,0)])[0][2])
    def test_unknown_count(self):self.assertEqual(analyse([[-1,None,-2]],[(0,0)],0)['unknown_cells'],1)
    def test_diagonal_blocked(self):self.assertEqual(analyse([[-1,5],[5,-1]],[(0,0)],0)['scenarios'][1]['ocean_connected_cells'],1)
    def test_multiple_seeds(self):self.assertEqual(analyse([[-1,5,-1]],[(0,0),(0,2)],0)['scenarios'][1]['ocean_connected_cells'],2)
    def test_sensitivity(self):self.assertEqual([s['ocean_connected_cells'] for s in analyse(GRID,SEEDS,1,1)['scenarios']],[4,4,7])
    def test_equal_area(self):self.assertEqual(analyse(GRID,SEEDS,0,cell_area_m2=25)['scenarios'][1]['connected_area_m2'],100)
    def test_bad_grid(self):
        for g in ([],[[1],[2,3]],[[float('nan')]],[[True]]):
            with self.subTest(g=g),self.assertRaises(ValueError):sill_levels(g,[(0,0)])
    def test_invalid_seeds(self):
        for s in ([],[(1,1)],[(4,0)],[(0,0),(0,0)],[(True,0)]):
            with self.subTest(s=s),self.assertRaises(ValueError):sill_levels(GRID,s)
    def test_invalid_options(self):
        for kwargs in ({'vertical_margin':-1},{'cell_area_m2':0},{'cell_area_m2':float('inf')}):
            with self.subTest(kwargs=kwargs),self.assertRaises(ValueError):analyse(GRID,SEEDS,0,**kwargs)
    def test_never_approves(self):
        r=analyse(GRID,SEEDS,0);self.assertFalse(r['scientifically_validated']);self.assertFalse(r['publication_authorized'])
    def test_independent_flood_fill(self):
        rng=random.Random(9241)
        for _ in range(100):
            g=[[rng.choice([None,-4,-1,0,2,5]) for _ in range(7)] for _ in range(6)];g[0][0]=-3
            for water in (-5,-3,0,2,5):
                seen=set();q=deque([(0,0)]) if g[0][0]<=water else deque()
                while q:
                    i,j=q.popleft()
                    if (i,j) in seen:continue
                    seen.add((i,j))
                    for r,c in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
                        if 0<=r<6 and 0<=c<7 and g[r][c] is not None and g[r][c]<=water and (r,c) not in seen:q.append((r,c))
                self.assertEqual(analyse(g,[(0,0)],water)['scenarios'][1]['ocean_connected_cells'],len(seen))
