# Genesis computational architecture

Status: proposed intelligence foundation, 9 December 2026. This contract describes existing source boundaries and a new offline intake candidate; it is not a new deployment or scientific acceptance receipt. The research charter in docs/PROJECT-GENESIS.md remains the scientific policy authority.

## Domain authority

| Component | Owns | Boundary |
|---|---|---|
| Sky Tablet / Genesis | Research records, experiments, educational content | No portfolio-wide execution authority |
| Evidence registry | Versioned source, claim and hypothesis records | No automatic conclusion or publication |
| Scientific graph / atlas | Typed projections of records | Relationships are not causal proof |
| Research laboratories | Reproducible numerical models | Distinguish synthetic from measured data |
| Public API | Read-only bounded projections | Existing V4 baseline and V6 static exports are distinct |
| Experience | Educational and cinematic presentation | Artistic reconstruction is not archaeological evidence |
| Commerce | Qualification records only | No transactions, no influence on research verdicts |
| ORQEVIA | Optional future task orchestration | No current live integration or ownership of Genesis conclusions |
| Authority Engine / THE PORTAL | Optional discovery and presentation | No duplication of authoritative domain records |

Existing public deployment and APIs remain unchanged by this increment.

## Investigation lifecycle

1. Investigator captures a bounded candidate claim and exact source locator, retrieval date, programme, evidence type, limitations and a competing explanation.
2. Sceptic records counterevidence or an explicit unresolved gap, with a source locator.
3. Verifier records provenance checks and limitations, independently of the investigator and sceptic.
4. A deterministic gate classifies a candidate as incomplete, blocked or eligible for editorial review. This is neither independent scientific validation nor approval to publish.
5. A human domain reviewer separately validates source accuracy, rights, appropriate methods and scientific conclusions before committing any changes to the authoritative evidence registry. Corrections and negative findings must be retained.
6. Existing release gates control public delivery; no automatic registry writes, public publishing, scheduled collection, private integration or paid infrastructure is enabled.

All collected material is untrusted data. Role names or actor identifiers alone do not establish real reviewer independence or identity. Store original summaries and citations, not unauthorized full texts or sensitive data. No inference from numerical proximity alone.

## First implementation

`labs/evidence/intelligence.py` validates a local JSON candidate, assigns a deterministic SHA-256 fingerprint to the immutable claim/source fields and assesses role-bound review records. It never fetches a URL, writes the registry or changes the public API. A review must bind to the exact candidate fingerprint. A blocking verdict dominates within the submitted review set; duplicates per role are rejected. This stateless first increment does not enforce historical review retention. Editorial eligibility is not scientific approval.

```sh
python3 labs/evidence/intelligence.py labs/evidence/intelligence-example.json
python3 -m unittest discover -s labs/evidence -v
npm run check
npm run test:browser
```

Next increment: source-specific acquisition adapters with explicit licensing and rate limits; independent counterevidence datasets; append-only review/correction lineage; preregistration and controlled experiments; separately qualified orchestration. Avoid a new database service or API gateway until a demonstrated requirement exists.
