"""Check the packaged engines, not a reimplementation."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

from pyramid_lab import compare
from build_portable import FILES, ROOT, build


class PortableGenesisTests(unittest.TestCase):
    def run_lab(self, archive, folder, *args):
        return subprocess.run([sys.executable, "-I", "-S", str(archive), *args],
                              cwd=folder, capture_output=True, text=True, timeout=90)

    def test_exact_package_and_isolated_geometry(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            first, second = folder / "genesis.pyz", folder / "repeat.pyz"
            receipt = build(first)
            build(second)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            self.assertEqual(receipt["sha256"], hashlib.sha256(first.read_bytes()).hexdigest())
            with zipfile.ZipFile(first) as z:
                self.assertEqual(set(z.namelist()), set(FILES))
                self.assertIsNone(z.testzip())
                for name, rel in FILES.items():
                    self.assertEqual(z.read(name), (ROOT / rel).read_bytes())
            for height, side, scale in [(146.5, 230.3, 43200), (140., 220., 42000)]:
                result = self.run_lab(first, folder, "geometry", "--height", str(height),
                                      "--side", str(side), "--scale", str(scale))
                self.assertEqual(result.returncode, 0, result.stderr)
                output = json.loads(result.stdout)
                self.assertEqual(output["result"], compare(height, side, scale))
                scales = output["separately_fitted_scales"]
                self.assertNotEqual(scales["polar_radius"], scales["equatorial_circumference"])
                self.assertEqual(output["evidence_class"], "EXPLORATORY_NUMERICAL_COMPARISON")
            for bad in ("0", "-1", "nan", "inf"):
                result = self.run_lab(first, folder, "geometry", "--height="+bad)
                self.assertEqual(result.returncode, 2)
            with self.assertRaises(FileExistsError):
                build(first)

    def test_synthetic_experiment_matches_owning_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            archive = folder / "genesis.pyz"
            build(archive)
            source = subprocess.run([sys.executable, "-I", "-S",
                                     str(ROOT / "labs/observatory/cosmic_address.py")],
                                    cwd=folder, capture_output=True, text=True, check=True, timeout=90)
            result = self.run_lab(archive, folder, "cosmic", "--seed", "20261204")
            self.assertEqual(result.returncode, 0, result.stderr)
            output = json.loads(result.stdout)
            self.assertEqual(output["result"], json.loads(source.stdout))
            self.assertTrue(output["result"]["synthetic_only"])
            self.assertIsNone(output["result"]["surface_example"]["without_phase"])
            self.assertEqual(output["evidence_class"], "SYNTHETIC_FINITE_GRID")
            self.assertEqual(self.run_lab(archive, folder, "cosmic", "--seed", "-1").returncode, 2)


if __name__ == "__main__":
    unittest.main()
