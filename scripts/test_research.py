"""Run each research suite in its own process to preserve import isolation."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
LABS = ("cloud", "evidence", "observatory", "api", "public", "operations", "atlas", "education")

if __name__ == "__main__":
    for lab in LABS:
        result = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", f"labs/{lab}", "-v"],
            cwd=ROOT,
        )
        if result.returncode:
            sys.exit(result.returncode if result.returncode > 0 else 1)
