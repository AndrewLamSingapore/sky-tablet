import copy
import unittest
from intelligence import fingerprint
from intelligence_ledger import GENESIS, append_event, event, replay
from test_intelligence import CANDIDATE, reviews


def initial():
    return append_event([], "candidate", {"candidate": CANDIDATE, "supersedes": None,
                                          "reason": "Synthetic fixture"})


def add_review(events, review):
    return append_event(events, "review", {"candidate_id": review["fingerprint"],
                                          "review": review})


class LedgerTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(replay([])["checkpoint"], {"count": 0, "head": GENESIS})

    def test_review_completion(self):
        events = initial()
        for review in reviews():
            events = add_review(events, review)
        state = replay(events)
        self.assertEqual(state["candidates"][0]["state"], "eligible_for_editorial_review")
        self.assertFalse(state["publication_authorized"])
        self.assertFalse(state["scientifically_validated"])

    def test_block_preserved_on_correction(self):
        old = initial()
        review = dict(reviews()[1], verdict="block")
        old = add_review(old, review)
        checkpoint = replay(old)["checkpoint"]
        corrected = dict(CANDIDATE, claim="Corrected synthetic claim")
        new = append_event(old, "candidate", {"candidate": corrected,
                           "supersedes": fingerprint(CANDIDATE), "reason": "Correction"}, checkpoint)
        state = replay(new, checkpoint)
        self.assertEqual(state["candidates"][0]["state"], "blocked")
        self.assertFalse(state["candidates"][0]["current"])
        self.assertEqual(state["candidates"][1]["state"], "incomplete")
        self.assertTrue(state["trusted_checkpoint_checked"])
        with self.assertRaises(ValueError):
            add_review(new, reviews()[0])

    def test_tampering(self):
        events = copy.deepcopy(initial())
        events[0]["payload"]["reason"] = "Changed without rehashing"
        with self.assertRaises(ValueError):
            replay(events)

    def test_checkpoint_detects_rewrite(self):
        events = initial()
        checkpoint = replay(events)["checkpoint"]
        altered = copy.deepcopy(events[0]["payload"])
        altered["reason"] = "Rewritten and rehashed"
        forged = [event(1, GENESIS, "candidate", altered)]
        with self.assertRaises(ValueError):
            replay(forged, checkpoint)

    def test_checkpoint_detects_truncation(self):
        with self.assertRaises(ValueError):
            replay([], replay(initial())["checkpoint"])

    def test_duplicate_review(self):
        events = add_review(initial(), reviews()[0])
        with self.assertRaises(ValueError):
            add_review(events, reviews()[0])

    def test_unknown_correction(self):
        with self.assertRaises(ValueError):
            append_event([], "candidate", {"candidate": CANDIDATE, "supersedes": "unknown",
                                           "reason": "Invalid fixture"})

    def test_unknown_event(self):
        with self.assertRaises(ValueError):
            append_event(initial(), "publish", {})

    def test_append_does_not_mutate(self):
        events = initial()
        snapshot = copy.deepcopy(events)
        add_review(events, reviews()[0])
        self.assertEqual(events, snapshot)


if __name__ == "__main__":
    unittest.main()
