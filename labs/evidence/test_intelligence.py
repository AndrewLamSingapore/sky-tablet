import copy
import unittest
from intelligence import assess, fingerprint, unique_pairs

CANDIDATE = {
    "programme": "P02", "claim": "Synthetic example, not a research finding",
    "source_url": "https://example.org/method", "locator": "Example section",
    "retrieved_on": "2026-12-09", "evidence_type": "synthetic_experiment",
    "limitations": "Illustration only", "alternative": "Chance resemblance",
}


def reviews(candidate=CANDIDATE):
    return [{"role": role, "actor": role + "-example", "fingerprint": fingerprint(candidate),
             "verdict": "pass", "note": "Synthetic review fixture only",
             "source_url": "https://example.org/method", "locator": "Fixture"}
            for role in ("investigator", "sceptic", "verifier")]


class IntelligenceTests(unittest.TestCase):
    def test_no_reviews_incomplete(self):
        result = assess(CANDIDATE, [])
        self.assertEqual(result["state"], "incomplete")
        self.assertEqual(len(result["missing_roles"]), 3)

    def test_complete_never_authorizes_publication(self):
        result = assess(CANDIDATE, reviews())
        self.assertEqual(result["state"], "eligible_for_editorial_review")
        self.assertFalse(result["publication_authorized"])
        self.assertFalse(result["scientifically_validated"])

    def test_block_dominates_missing(self):
        r = reviews()[:1]
        r[0]["verdict"] = "block"
        self.assertEqual(assess(CANDIDATE, r)["state"], "blocked")

    def test_duplicate_actor_casefold(self):
        r = reviews()
        r[1]["actor"] = r[0]["actor"].upper()
        with self.assertRaises(ValueError):
            assess(CANDIDATE, r)

    def test_duplicate_role(self):
        r = reviews()
        r[1]["role"] = r[0]["role"]
        with self.assertRaises(ValueError):
            assess(CANDIDATE, r)

    def test_changed_claim_invalidates_review(self):
        candidate = dict(CANDIDATE, claim="Changed claim")
        with self.assertRaises(ValueError):
            assess(candidate, reviews())

    def test_invalid_fields(self):
        for patch in ({"programme": "P08"}, {"source_url": "http://example.org"},
                      {"source_url": "https://user:pass@example.org"}, {"retrieved_on": "2026-02-30"},
                      {"limitations": ""}, {"extra": "unexpected"}):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                fingerprint(dict(CANDIDATE, **patch))

    def test_deterministic_order(self):
        self.assertEqual(fingerprint(CANDIDATE), fingerprint(dict(reversed(list(CANDIDATE.items())))))

    def test_duplicate_json_key(self):
        with self.assertRaises(ValueError):
            unique_pairs([("claim", "a"), ("claim", "b")])

    def test_does_not_mutate(self):
        candidate, r = copy.deepcopy(CANDIDATE), reviews()
        old = copy.deepcopy((candidate, r))
        assess(candidate, r)
        self.assertEqual((candidate, r), old)


if __name__ == "__main__":
    unittest.main()
