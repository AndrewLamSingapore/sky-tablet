import math
import unittest

from search_control import search_control
from model import pole, separation, star_vector


class SearchControlTests(unittest.TestCase):
    def test_single_epoch_matches_cap_and_same_null_hits(self):
        result = search_control("Polaris", 2000, 2000, 1, draws=200, seed=7)
        angle = separation(pole(2000), star_vector("Polaris"))
        self.assertAlmostEqual(result["minimum_separation_deg"], angle, places=9)
        self.assertAlmostEqual(result["fixed_epoch_cap_probability"],
                               (1-math.cos(math.radians(angle)))/2)
        self.assertEqual(result["fixed_null_hits"], result["scan_null_hits"])
        self.assertEqual(result["fixed_epoch_cap_probability"],
                         result["scan_union_upper_bound"])

    def test_scan_counts_include_fixed_and_grid_minimum(self):
        result = search_control("Thuban", -4000, -1000, 100, draws=300, seed=42)
        self.assertGreaterEqual(result["scan_null_hits"], result["fixed_null_hits"])
        self.assertLessEqual(result["scan_null_hits"], result["draws"])
        expected = min(result["epoch_grid"],
                       key=lambda y: separation(pole(y), star_vector("Thuban")))
        self.assertEqual(result["best_grid_epoch"], expected)
        self.assertAlmostEqual(result["scan_union_upper_bound"],
                               min(1, len(result["epoch_grid"])*result["fixed_epoch_cap_probability"]))
        self.assertTrue(result["synthetic_null_only"])

    def test_determinism(self):
        args = ("Vega", 0, 4000, 200)
        self.assertEqual(search_control(*args, draws=50, seed=13),
                         search_control(*args, draws=50, seed=13))

    def test_invalid_grid_and_simulation_bounds(self):
        cases = [("unknown", 0, 100, 10, 1, 1),
                 ("Polaris", -12001, 0, 100, 1, 1),
                 ("Polaris", 0, 11, 10, 1, 1),
                 ("Polaris", 0, 281, 1, 1, 1),
                 ("Polaris", 0, 100, 0, 1, 1),
                 ("Polaris", 0, 100, 10, 2001, 1),
                 ("Polaris", 0, 100, 10, True, 1),
                 ("Polaris", 0, 100, 10, 1, -1)]
        for star, start, stop, step, draws, seed in cases:
            with self.subTest(case=(star, start, stop, step, draws, seed)), self.assertRaises(ValueError):
                search_control(star, start, stop, step, draws=draws, seed=seed)


if __name__ == "__main__":
    unittest.main()
