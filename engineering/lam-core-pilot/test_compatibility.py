"""Opt-in compatibility checks; do not alter the production registry."""
import json
import math
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

from lam_core import require_nonblank, require_positive_finite

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "labs" / "evidence"))
from registry import build, experiment


class CompatibilityTests(unittest.TestCase):
    def test_registry_text_matches_shared_validator(self):
        for value in ("", " \t\n", None, 1, True, [], {}, "水", "  title  "):
            with self.subTest(value=value), tempfile.TemporaryDirectory() as temp:
                seed = Path(temp) / "seed.json"
                seed.write_text(json.dumps({"version": 1, "source": [
                    {"id": "S1", "title": value, "url": "https://example.org",
                     "kind": "synthetic", "scope": "pilot"}],
                    "claim": [], "hypothesis": [], "relation": []}), encoding="utf-8")
                try:
                    require_nonblank(value, field="title")
                    accepted = True
                except ValueError:
                    accepted = False
                with sqlite3.connect(":memory:") as db:
                    if accepted:
                        build(db, seed)
                        self.assertEqual(db.execute("select title from source").fetchone()[0], value)
                    else:
                        with self.assertRaisesRegex(ValueError, "Empty or invalid field"):
                            build(db, seed)

    def test_standard_numeric_input_predicate(self):
        for value in (0, -1, 1, 1.5, 1e-300, float("nan"), float("inf")):
            with self.subTest(value=value):
                expected = math.isfinite(value) and value > 0
                if expected:
                    self.assertIs(require_positive_finite(value), value)
                else:
                    with self.assertRaises(ValueError):
                        require_positive_finite(value)

    def test_boolean_difference_is_explicit(self):
        self.assertTrue(math.isfinite(True) and True > 0)
        self.assertEqual(experiment(height=True)["height_m"], True)
        with self.assertRaises(ValueError):
            require_positive_finite(True)

    def test_registry_retains_derived_range_checks(self):
        self.assertEqual(require_positive_finite(1e308), 1e308)
        with self.assertRaises(ValueError):
            experiment(scale=1e308)
        with self.assertRaises(ValueError):
            experiment(height=5e-324)


if __name__ == "__main__":
    unittest.main()
