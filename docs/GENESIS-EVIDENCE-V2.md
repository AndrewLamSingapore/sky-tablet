# Genesis Evidence Intelligence V2 — local engineering release
2 December 2026. Base Sky Tablet main 8fbcaa555c52e965487427812ed3fbef8a56e30c. ORQEVIA shared references reviewed at 2bebfe715e89918ea6bc83061fbebb6b695a7998; dated manifest is not runtime authority. This branch is isolated from pending PR #41 and does not change public hosting, production routes, credentials or budget.

## Local execution (Python 3, standard library)
Run from repository root:
```sh
python3 -m unittest discover -s labs/evidence -v
python3 labs/evidence/registry.py init evidence.sqlite
python3 labs/evidence/registry.py search evidence.sqlite pyramid
python3 labs/evidence/registry.py experiment --scale 43200
python3 labs/evidence/registry.py report evidence.sqlite research-preview.html
python3 labs/evidence/graph.py --query Keenan
python3 labs/evidence/graph.py --node C01 --depth 2
python3 labs/evidence/graph.py --output graph.json
python3 labs/evidence/explorer.py knowledge-graph.html
```
The initial database and output paths must not already exist. Keep generated databases, reports and local caches out of Git; the versioned seed, schema and generators are the reproducible source. Open the generated explorer in a browser; it uses no external requests until a visitor chooses a source link. Existing cloud calculator remains intact. The V1 registry uses indexed NASA reference radii and computes circumference from equatorial radius; the earlier cloud calculator uses rounded references. Do not silently mix the two.

## Graph contract
20 initial nodes: seven programme categories, five sources, five claims, three hypotheses. Fourteen directed, labelled edges: five source-to-claim attribution links, three programme-to-hypothesis links, six claim-to-hypothesis relations. The only populated programme is P02 Mathematics and geometry. The other six are explicitly empty placeholders, not findings. Search, filtered list, bounded neighbourhood (0–3 hops), JSON export and an offline visual explorer are implemented. Relationships are not causal inference, proof, calibrated probabilities or scientific consensus. The seed is the same V1 content; its provisional and limited review labels are preserved.

## Scientific controls
Operation 43,200 is exploratory, not preregistered. With rounded dimensions the calculated scaled height is 6,328.8 km and perimeter 39,795.84 km. Near agreement does not show ancient design intent; two exact-fit scales differ. Height/perimeter constraints are not independent. Keenan is a guest author; Hancock's book edition/page, primary survey uncertainty, NASA direct table and Bartlett full text remain to be reviewed. Next controlled study requires a dated protocol before acquiring a comparator dataset, selection and measurement rules, allowed scales, targets, uncertainty, an explicit null model accounting for multiple comparisons, and independent evidence of intent. Publish negative results too.

## Cloud engineering exercise
Explain the SQLite primary/foreign keys, parameterized search, breadth-first graph traversal, deterministic projection and escaped JSON output. Reproduce commands, record revision/results and explain failures independently. Future architecture exercise: read-only static frontend, versioned public graph export, isolated compute and data store for reviewed research, managed identity/RBAC, monitoring, cost limits and backup/restore. No Azure resources, server API, AI service, live ORQEVIA integration or paid products provisioned. Future Observatory must validate an astronomical model against reference ephemerides before historical claims. No new commerce or private data.

## Acceptance
Local regression: 15 tests across registry, graph and explorer. Generated HTML exercised in headless Chromium at 390px and 1440px (search, kind filter, empty programme and no horizontal overflow or JS errors); physical-device and deployed-browser checks remain separate. This local result does not establish GitHub CI or deployment acceptance. Reconcile with current main and existing release gates before opening a release PR. No production claims or portfolio status updates.
