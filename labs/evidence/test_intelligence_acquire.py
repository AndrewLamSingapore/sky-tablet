import json
import unittest
from unittest.mock import patch
from intelligence_acquire import MAX_BYTES, QUERIES, NoRedirect, normalize, request_url, fetch

ITEM = {"DOI": "10.1234/example", "title": ["Synthetic title"],
        "publisher": "Synthetic publisher", "type": "journal-article", "abstract": "Not retained"}


def response(items):
    return json.dumps({"status": "ok", "message-type": "work-list", "message": {"items": items}}).encode()


def parse(raw, rows=5):
    return normalize(raw, "P03", rows, "2026-12-09T00:00:00+00:00", "local_fixture")


class AcquisitionTests(unittest.TestCase):
    def test_all_programmes(self):
        self.assertEqual(len(QUERIES), 7)
        for programme in QUERIES:
            self.assertTrue(request_url(programme, 5).startswith("https://api.crossref.org/works?"))

    def test_metadata_only(self):
        result = parse(response([ITEM]))
        self.assertEqual(result["leads"][0]["doi"], "10.1234/example")
        self.assertNotIn("abstract", result["leads"][0])
        self.assertFalse(result["scientifically_validated"])
        self.assertFalse(result["publication_authorized"])

    def test_duplicate_doi(self):
        result = parse(response([ITEM, dict(ITEM, DOI="10.1234/EXAMPLE")]))
        self.assertEqual(len(result["leads"]), 1)
        self.assertEqual(result["rejected_or_duplicate"], 1)

    def test_bad_doi(self):
        result = parse(response([dict(ITEM, DOI="https://example.org")]))
        self.assertEqual(result["leads"], [])

    def test_bad_item(self):
        result = parse(response([None, dict(ITEM, title=[])]))
        self.assertEqual(result["rejected_or_duplicate"], 2)

    def test_response_bounds(self):
        for raw in (b"x" * (MAX_BYTES + 1), response([ITEM] * 6), b"{}", b'{"status":"ok","status":"bad"}'):
            with self.subTest(raw=raw[:30]), self.assertRaises(ValueError):
                parse(raw)

    def test_request_bounds(self):
        for programme, rows in (("P08", 5), ("P03", 0), ("P03", 11), ("P03", True)):
            with self.assertRaises(ValueError):
                request_url(programme, rows)

    def test_redirect_rejected(self):
        self.assertIsNone(NoRedirect().redirect_request(None, None, 302, "", {}, "https://other.example"))

    @patch("intelligence_acquire.build_opener")
    def test_single_bounded_fetch(self, opener):
        result = opener.return_value.open.return_value.__enter__.return_value
        result.status = 200
        result.headers.get_content_type.return_value = "application/json"
        result.read.return_value = response([ITEM])
        self.assertEqual(fetch("P03", 1), response([ITEM]))
        opener.return_value.open.assert_called_once()
        result.read.assert_called_once_with(MAX_BYTES + 1)

    @patch("intelligence_acquire.build_opener")
    def test_provider_media_type(self, opener):
        result = opener.return_value.open.return_value.__enter__.return_value
        result.status = 200
        result.headers.get_content_type.return_value = "application/vnd.crossref-api-message+json"
        result.read.return_value = response([ITEM])
        self.assertEqual(fetch("P03", 1), response([ITEM]))
        result.headers.get_content_type.return_value = "text/html"
        with self.assertRaises(ValueError):
            fetch("P03", 1)

    def test_stable_response_fingerprint(self):
        raw = response([ITEM])
        self.assertEqual(parse(raw)["response_sha256"], parse(raw)["response_sha256"])


if __name__ == "__main__":
    unittest.main()
