"""Offline Genesis candidate intake. No network, registry mutation or publication."""
import argparse
import hashlib
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

PROGRAMMES = frozenset(f"P{i:02}" for i in range(1, 8))
TYPES = frozenset(("measurement", "peer_reviewed_interpretation", "historical_text",
                   "testimony", "speculation", "synthetic_experiment", "missing_evidence"))
ROLES = ("investigator", "sceptic", "verifier")
FIELDS = ("programme", "claim", "source_url", "locator", "retrieved_on",
          "evidence_type", "limitations", "alternative")
REVIEW_FIELDS = ("role", "actor", "fingerprint", "verdict", "note", "source_url", "locator")
MAX_BYTES = 65536


def exact_keys(value, fields):
    if not isinstance(value, dict) or set(value) != set(fields):
        raise ValueError("Unexpected or missing fields")


def bounded_text(value, label, limit=2000):
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError(f"Invalid {label}")
    if any(ord(c) < 32 and c not in "\n\t" for c in value):
        raise ValueError(f"Invalid control character in {label}")
    return value.strip()


def source_url(value):
    value = bounded_text(value, "source URL", 1024)
    url = urlsplit(value)
    if (url.scheme != "https" or not url.hostname or url.username or url.password
            or any(c.isspace() for c in value)):
        raise ValueError("Source must be a credential-free HTTPS reference")
    return value


def fingerprint(candidate):
    exact_keys(candidate, FIELDS)
    normalized = {key: bounded_text(candidate[key], key) for key in FIELDS}
    if normalized["programme"] not in PROGRAMMES or normalized["evidence_type"] not in TYPES:
        raise ValueError("Unknown programme or evidence type")
    normalized["source_url"] = source_url(normalized["source_url"])
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", normalized["retrieved_on"]):
        raise ValueError("Retrieval date must be YYYY-MM-DD")
    date.fromisoformat(normalized["retrieved_on"])
    payload = json.dumps(normalized, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def assess(candidate, reviews):
    digest = fingerprint(candidate)
    if not isinstance(reviews, list) or len(reviews) > len(ROLES):
        raise ValueError("Expected at most one review per role")
    seen_roles, seen_actors, blockers = set(), set(), []
    for review in reviews:
        exact_keys(review, REVIEW_FIELDS)
        role = bounded_text(review["role"], "role", 32)
        actor = bounded_text(review["actor"], "actor", 128).casefold()
        if role not in ROLES or role in seen_roles or actor in seen_actors:
            raise ValueError("Each role and declared actor must be distinct")
        if review["fingerprint"] != digest:
            raise ValueError("Review does not bind to this candidate")
        verdict = bounded_text(review["verdict"], "verdict", 32)
        if verdict not in ("pass", "block"):
            raise ValueError("Invalid verdict")
        bounded_text(review["note"], "review note")
        source_url(review["source_url"])
        bounded_text(review["locator"], "review locator")
        seen_roles.add(role)
        seen_actors.add(actor)
        if verdict == "block":
            blockers.append(role)
    missing = [role for role in ROLES if role not in seen_roles]
    state = "blocked" if blockers else "incomplete" if missing else "eligible_for_editorial_review"
    return {"version": 1, "fingerprint": digest, "state": state,
            "missing_roles": missing, "blocking_roles": blockers,
            "publication_authorized": False, "scientifically_validated": False,
            "limitation": "Structural checks only; declared actor independence and source accuracy are unverified."}


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key")
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate_file", type=Path)
    args = parser.parse_args()
    try:
        with args.candidate_file.open("rb") as stream:
            raw = stream.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("Candidate file exceeds size limit")
        data = json.loads(raw, object_pairs_hook=unique_pairs)
        exact_keys(data, ("candidate", "reviews"))
        print(json.dumps(assess(data["candidate"], data["reviews"]), indent=2))
    except (OSError, ValueError, UnicodeError, RecursionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
