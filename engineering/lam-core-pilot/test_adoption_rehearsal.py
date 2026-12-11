"""Test-only differential rehearsal of the proposed text adapter.

No production source or runtime dependency is changed by this test.
"""
import copy
import json
import sqlite3
import sys
import tempfile
import types
import unittest
from pathlib import Path

from lam_core import require_nonblank

ROOT = Path(__file__).resolve().parents[2] / "labs" / "evidence"
sys.path.insert(0, str(ROOT))
import registry

OLD = "            if any(not isinstance(row[k],str) or not row[k].strip() for row in rows for k in keys): raise ValueError('Empty or invalid field')"
NEW = """            for row in rows:
                for k in keys:
                    value = row[k]
                    try:
                        require_nonblank(value)
                    except ValueError:
                        raise ValueError('Empty or invalid field') from None"""
TABLES = {
    "source": ("id", "title", "url", "kind", "scope"),
    "claim": ("id", "statement", "source_id", "locator", "evidence_type", "uncertainty", "review"),
    "hypothesis": ("id", "statement", "test", "status"),
    "relation": ("claim_id", "hypothesis_id", "role", "note"),
}
SEED = {
    "version": 1,
    "source": [{"id":"S1","title":"  水  ","url":"https://example.org","kind":"synthetic","scope":"pilot"}],
    "claim": [{"id":"C1","statement":"claim","source_id":"S1","locator":"p1","evidence_type":"test","uncertainty":"unknown","review":"pending"}],
    "hypothesis": [{"id":"H1","statement":"hypothesis","test":"test","status":"open"}],
    "relation": [{"claim_id":"C1","hypothesis_id":"H1","role":"context","note":"note"}],
}


def candidate_module():
    # Execute only the checked-out repository's own source with a single,
    # guarded substitution. A changed production predicate fails the rehearsal.
    source = (ROOT / "registry.py").read_text(encoding="utf-8")
    if source.count(OLD) != 1:
        raise AssertionError("Registry predicate changed; requalify adapter")
    candidate = types.ModuleType("registry_adapter_rehearsal")
    candidate.__file__ = str(ROOT / "registry.py")
    candidate.require_nonblank = require_nonblank
    exec(compile(source.replace(OLD, NEW, 1), candidate.__file__, "exec"),
         candidate.__dict__)
    return candidate


def outcome(module, seed):
    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp) / "seed.json"
        path.write_text(json.dumps(seed, ensure_ascii=False), encoding="utf-8")
        with sqlite3.connect(":memory:") as db:
            try:
                module.build(db, path)
                result = ("ok", module.search(db), module.render(db))
            except (ValueError, KeyError, TypeError, sqlite3.Error) as exc:
                result = ("error", type(exc).__name__, str(exc))
            counts = {}
            for table in TABLES:
                exists = db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone()
                if exists:
                    counts[table] = db.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
            return result, counts, db.in_transaction


class AdoptionRehearsal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.candidate = candidate_module()

    def compare(self, seed):
        original = outcome(registry, seed)
        self.assertEqual(original, outcome(self.candidate, seed))
        return original

    def test_valid_fixture_and_actual_seed(self):
        self.assertEqual(self.compare(SEED)[0][0], "ok")
        actual = json.loads((ROOT / "seed.json").read_text(encoding="utf-8"))
        self.assertEqual(self.compare(actual)[0][0], "ok")

    def test_every_field_invalid_and_missing(self):
        for table, keys in TABLES.items():
            for key in keys:
                for value in ("", " \t\n", "\u2003", None, 1, True, [], {}):
                    with self.subTest(table=table, key=key, value=value):
                        seed = copy.deepcopy(SEED)
                        seed[table][0][key] = value
                        self.assertEqual(self.compare(seed)[0],
                                         ("error", "ValueError", "Empty or invalid field"))
                with self.subTest(table=table, missing=key):
                    seed = copy.deepcopy(SEED)
                    del seed[table][0][key]
                    self.assertEqual(self.compare(seed)[0][:2], ("error", "KeyError"))

    def test_whitespace_unicode_and_domain_constraints(self):
        seed = copy.deepcopy(SEED)
        seed["claim"][0]["statement"] = "  水\n"
        seed["relation"][0]["note"] = "\u200b"
        self.assertEqual(self.compare(seed)[0][0], "ok")
        for table, key, value in (("claim","source_id","absent"), ("relation","role","invalid")):
            with self.subTest(table=table, key=key):
                seed = copy.deepcopy(SEED)
                seed[table][0][key] = value
                self.assertEqual(self.compare(seed)[0][:2], ("error", "IntegrityError"))

    def test_short_circuit_error_order(self):
        seed = copy.deepcopy(SEED)
        seed["claim"][0]["id"] = ""
        del seed["claim"][0]["statement"]
        self.assertEqual(self.compare(seed)[0],
                         ("error", "ValueError", "Empty or invalid field"))

    def test_numeric_path_unchanged(self):
        self.assertEqual(registry.experiment(), self.candidate.experiment())
        self.assertEqual(registry.experiment(height=True),
                         self.candidate.experiment(height=True))
