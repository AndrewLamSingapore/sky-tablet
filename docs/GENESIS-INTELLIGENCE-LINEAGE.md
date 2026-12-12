# Genesis review and correction lineage

Second engineering candidate, 9 December 2026. Stacked on intelligence foundation PR #55. No public API change, cloud provisioning, registry mutation or scientific validation.

The offline ledger records a candidate or a review as a sequential SHA-256-linked JSON event. A correction creates a new candidate with a reference to its prior unsuperseded record; previous review verdicts remain visible and new candidates require fresh reviews. Corrections cannot switch research programmes. Duplicate review roles and declared actors are rejected through the existing qualification gate.

The ledger is tamper-evident relative to an independently trusted checkpoint (event count and head digest); it is NOT intrinsically immutable, authenticated, signed or proof of reviewer independence. An attacker able to replace the entire file can rehash it. Retain a trusted receipt independently and require it on subsequent verification. Git branch review and external receipt retention remain operational requirements. No automatic publication or scientific approval is permitted.

```sh
python3 -m unittest discover -s labs/evidence -v
python3 labs/evidence/intelligence_ledger.py ledger.json --trusted-checkpoint receipt.json
```

Input ledger is a JSON array, initially empty. Use the pure Python append_event function to build a candidate event with candidate, supersedes (null for initial candidates), reason; or a review event with candidate_id and review. The function returns a new array without modifying input or writing files. Persist it deliberately through version control. The CLI verifies only; its checkpoint output is a receipt to retain separately. Do not fabricate review events, treat role identifiers as authenticated identity, or interpret structural eligibility as science.

Next: separately qualified source acquisition, source revision capture and independently controlled review identity; only after verification consider registry integration.
