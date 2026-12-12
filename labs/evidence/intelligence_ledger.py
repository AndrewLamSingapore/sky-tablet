"""Offline, tamper-evident Genesis review lineage; not an authenticated audit service."""
import argparse
import hashlib
import json
from pathlib import Path
from intelligence import assess, bounded_text, exact_keys, fingerprint, unique_pairs

GENESIS = "0" * 64
MAX_BYTES = 1048576
MAX_EVENTS = 1000


def event_hash(index, previous, kind, payload):
    record = {"index": index, "previous": previous, "kind": kind, "payload": payload}
    return hashlib.sha256(json.dumps(record, sort_keys=True, ensure_ascii=True,
                                     separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def event(index, previous, kind, payload):
    return {"index": index, "previous": previous, "kind": kind, "payload": payload,
            "hash": event_hash(index, previous, kind, payload)}


def replay(events, checkpoint=None):
    if not isinstance(events, list) or len(events) > MAX_EVENTS:
        raise ValueError("Invalid event count")
    if checkpoint is not None:
        exact_keys(checkpoint, ("count", "head"))
        count = checkpoint["count"]
        if type(count) is not int or not 0 <= count <= len(events):
            raise ValueError("Trusted checkpoint missing from ledger")
        if count == 0 and checkpoint["head"] != GENESIS:
            raise ValueError("Invalid genesis checkpoint")
    previous, records, successors = GENESIS, {}, {}
    for i, record in enumerate(events, 1):
        exact_keys(record, ("index", "previous", "kind", "payload", "hash"))
        if type(record["index"]) is not int or record["index"] != i or record["previous"] != previous:
            raise ValueError("Broken event sequence")
        kind, payload = record["kind"], record["payload"]
        digest = event_hash(i, previous, kind, payload)
        if record["hash"] != digest:
            raise ValueError("Event integrity failure")
        if checkpoint is not None and i == count and digest != checkpoint["head"]:
            raise ValueError("Trusted checkpoint mismatch")
        if kind == "candidate":
            exact_keys(payload, ("candidate", "supersedes", "reason"))
            bounded_text(payload["reason"], "lineage reason")
            candidate = payload["candidate"]
            identity = fingerprint(candidate)
            parent = payload["supersedes"]
            if identity in records:
                raise ValueError("Candidate already recorded")
            if parent is not None:
                if not isinstance(parent, str) or parent not in records or parent in successors:
                    raise ValueError("Correction must reference an unsuperseded prior candidate")
                if records[parent]["candidate"]["programme"] != candidate["programme"]:
                    raise ValueError("Correction cannot change programme")
                successors[parent] = identity
            records[identity] = {"candidate": candidate, "reviews": [], "supersedes": parent}
        elif kind == "review":
            exact_keys(payload, ("candidate_id", "review"))
            identity = payload["candidate_id"]
            if not isinstance(identity, str) or identity not in records or identity in successors:
                raise ValueError("Review must target a current known candidate")
            item = records[identity]
            proposed = item["reviews"] + [payload["review"]]
            assess(item["candidate"], proposed)
            item["reviews"] = proposed
        else:
            raise ValueError("Unknown event type")
        previous = digest
    results = []
    for identity, item in records.items():
        status = assess(item["candidate"], item["reviews"])
        results.append({**status, "supersedes": item["supersedes"],
                        "superseded_by": successors.get(identity),
                        "current": identity not in successors})
    return {"version": 1, "checkpoint": {"count": len(events), "head": previous},
            "trusted_checkpoint_checked": checkpoint is not None, "candidates": results,
            "publication_authorized": False, "scientifically_validated": False,
            "limitation": "Hash-chain integrity only. Independently retained checkpoints are needed to detect history replacement; identities and source truth are not authenticated."}


def append_event(events, kind, payload, checkpoint=None):
    state = replay(events, checkpoint)
    receipt = state["checkpoint"]
    extended = events + [event(receipt["count"] + 1, receipt["head"], kind, payload)]
    replay(extended, receipt)
    return extended


def read_json(path):
    with path.open("rb") as stream:
        raw = stream.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("Input exceeds size limit")
    return json.loads(raw, object_pairs_hook=unique_pairs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    parser.add_argument("--trusted-checkpoint", type=Path)
    args = parser.parse_args()
    try:
        checkpoint = read_json(args.trusted_checkpoint) if args.trusted_checkpoint else None
        if args.trusted_checkpoint and checkpoint is None:
            raise ValueError("Trusted checkpoint must be an object")
        print(json.dumps(replay(read_json(args.ledger), checkpoint), indent=2))
    except (OSError, ValueError, TypeError, UnicodeError, RecursionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
