"""Bounded Crossref discovery. Metadata leads only; no claims, reviews or registry writes."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode, quote
from urllib.request import Request, build_opener, HTTPRedirectHandler, ProxyHandler
from intelligence import bounded_text, unique_pairs

QUERIES = {
    "P01": "archaeology origins civilization early settlements",
    "P02": "archaeological monument survey geometry measurement uncertainty",
    "P03": "archaeoastronomy precession stellar proper motion",
    "P04": "submerged prehistoric landscapes sea level reconstruction",
    "P05": "ancient textual transmission comparative mythology",
    "P06": "neuroscience consciousness experimental replication",
    "P07": "physics information computational foundations falsifiable predictions",
}
# Fixed endpoint, no user-supplied host or redirect.
ENDPOINT = "https://api.crossref.org/works"
MAX_BYTES = 524288
MAX_ROWS = 10
JSON_TYPES = ("application/json", "application/vnd.crossref-api-message+json")
DOI = re.compile(r"10\.[0-9]{4,9}/[A-Za-z0-9._;()/+:\-]+", re.ASCII)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def request_url(programme, rows):
    if programme not in QUERIES or type(rows) is not int or not 1 <= rows <= MAX_ROWS:
        raise ValueError("Invalid programme or row limit")
    return ENDPOINT + "?" + urlencode({"query.bibliographic": QUERIES[programme],
        "rows": rows, "select": "DOI,title,type,publisher"})


def normalize(raw, programme, rows, captured_at, origin):
    request_url(programme, rows)
    if not isinstance(raw, bytes) or len(raw) > MAX_BYTES:
        raise ValueError("Invalid response size")
    obj = json.loads(raw, object_pairs_hook=unique_pairs)
    if not isinstance(obj, dict) or obj.get("status") != "ok" or obj.get("message-type") != "work-list":
        raise ValueError("Unexpected Crossref response")
    message = obj.get("message")
    items = message.get("items") if isinstance(message, dict) else None
    if not isinstance(items, list) or len(items) > rows:
        raise ValueError("Unexpected response item count")
    leads, seen, rejected = [], set(), 0
    for item in items:
        try:
            if not isinstance(item, dict):
                raise ValueError("Invalid item")
            doi = bounded_text(item.get("DOI"), "DOI", 256).lower()
            if not DOI.fullmatch(doi):
                raise ValueError("Unsupported DOI format")
            titles = item.get("title")
            if not isinstance(titles, list) or not titles:
                raise ValueError("No title")
            title = bounded_text(titles[0], "title", 600)
            kind = bounded_text(item.get("type"), "type", 100)
            publisher = bounded_text(item.get("publisher"), "publisher", 300)
        except ValueError:
            rejected += 1
            continue
        if doi in seen:
            rejected += 1
            continue
        seen.add(doi)
        leads.append({"doi": doi, "source_url": "https://doi.org/" + quote(doi, safe="/"),
                      "title": title, "publisher": publisher, "type": kind,
                      "state": "unreviewed_bibliographic_lead"})
    return {"version": 1, "programme": programme, "query": QUERIES[programme],
            "provider": "Crossref", "origin": origin, "captured_at": captured_at,
            "response_sha256": hashlib.sha256(raw).hexdigest(), "rows_requested": rows,
            "rejected_or_duplicate": rejected, "leads": leads,
            "scientifically_validated": False, "publication_authorized": False,
            "limitation": "Metadata only, not full-text review, evidence, or peer-review verification. Search coverage and update/retraction status are unverified."}


def fetch(programme, rows):
    url = request_url(programme, rows)
    opener = build_opener(ProxyHandler({}), NoRedirect())
    req = Request(url, headers={"Accept": ", ".join(JSON_TYPES), "User-Agent": "SkyTabletGenesis/1.0 (manual bibliographic research)"})
    with opener.open(req, timeout=10) as response:
        if response.status != 200 or response.headers.get_content_type() not in JSON_TYPES:
            raise ValueError("Unexpected response status or media type")
        raw = response.read(MAX_BYTES + 1)
    return raw


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("programme", choices=sorted(QUERIES))
    parser.add_argument("--rows", type=int, default=5)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--fixture", type=Path)
    mode.add_argument("--live", action="store_true")
    args = parser.parse_args()
    try:
        request_url(args.programme, args.rows)
        if args.live:
            raw = fetch(args.programme, args.rows)
        else:
            with args.fixture.open("rb") as stream:
                raw = stream.read(MAX_BYTES + 1)
        result = normalize(raw, args.programme, args.rows,
                           datetime.now(timezone.utc).isoformat(), "live" if args.live else "local_fixture")
        print(json.dumps(result, indent=2, ensure_ascii=True))
    except (OSError, ValueError, UnicodeError, RecursionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
