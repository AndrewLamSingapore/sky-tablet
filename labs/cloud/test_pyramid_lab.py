import unittest
from pyramid_lab import compare

class PyramidLabTests(unittest.TestCase):
    def test_reference_inputs(self):
        result = compare(146.5, 230.3, 43200)
        self.assertAlmostEqual(result["scaled_height_km"], 6328.8)
        self.assertAlmostEqual(result["scaled_perimeter_km"], 39795.84)
        self.assertAlmostEqual(result["polar_radius_difference_percent"], abs(6328.8 / 6356.8 - 1) * 100)

    def test_changed_scale(self):
        self.assertAlmostEqual(compare(146.5, 230.3, 40000)["scaled_height_km"], 5860)

    def test_invalid_inputs(self):
        for values in [(0, 230, 43200), (146, -1, 43200), (146, 230, float("nan")), (float("inf"), 230, 43200), (1e308, 1e308, 1e308)]:
            with self.subTest(values=values), self.assertRaises(ValueError):
                compare(*values)

if __name__ == "__main__":
    unittest.main()
