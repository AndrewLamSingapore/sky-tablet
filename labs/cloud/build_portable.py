"""Reproducible standalone Genesis research ZIP application.

Allowlisted sources only. No third-party runtime, network service, data store,
real ephemeris or model weights included. Never overwrite an existing artifact.
"""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "__main__.py": "labs/cloud/portable_entry.py",
    "pyramid_lab.py": "labs/cloud/pyramid_lab.py",
    "cosmic_address.py": "labs/observatory/cosmic_address.py",
}


def build(output):
    payloads = {}
    for name, rel in FILES.items():
        path = ROOT / rel
        if path.is_symlink() or not path.is_file():
            raise ValueError("Missing reviewed regular source: " + rel)
        payloads[name] = path.read_bytes()
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("xb") as stream:
        try:
            with zipfile.ZipFile(stream, "w", compression=zipfile.ZIP_DEFLATED) as archive:
                for name, data in sorted(payloads.items()):
                    info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                    info.create_system = 3
                    info.external_attr = 0o100644 << 16
                    info.compress_type = zipfile.ZIP_DEFLATED
                    archive.writestr(info, data, compresslevel=9)
        except Exception:
            stream.close()
            output.unlink(missing_ok=True)
            raise
    return {
        "schema": 1, "file": output.name,
        "sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
        "source_sha256": {rel: hashlib.sha256(payloads[name]).hexdigest() for name, rel in FILES.items()},
        "runtime": "Python 3.10+ standard library only",
        "scope": "exploratory geometry and synthetic finite-grid experiments; not historical or astronomical proof",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    print(json.dumps(build(parser.parse_args().output), indent=2))
