# Genesis V6 — Scientific Discovery Atlas
2 December 2026. Stacked on V5 candidate 512ea497a0d600f8fe6f03259bb526bb6e77fc98; V1–V4 corrected public candidate 7d507602ba6b3478185d28b3ad245c4b6008eff0. Both predecessor browser workflows passed before this change. Source candidates are not production receipts.

## Scope
All seven research programmes now have initial source-linked material. Preserve the V2 graph and API (20 nodes, 14 edges, 5 claims, 3 hypotheses) as a reproducible baseline. The V6 overlay adds 6 sources, 6 attributed claims and 6 open research questions; its expanded graph has 38 nodes and 32 edges. The overlay is generated from labs/atlas/atlas.json, not a separate service or second authoritative status record. Each source record includes locator, review scope/date, proposed test and limitation. Initial review does not equal independent scientific acceptance.

## Public destinations
- /research/atlas.html — seven programme cards with research questions and source links.
- /research/atlas-graph.html — expanded interactive graph.
- /research/data/atlas.json and /research/data/atlas-graph.json — versioned public exports.
- /research/index.html and /research/api.html — discovery and data navigation.
All are intended routes pending eligible publication. Original evidence, graph, Observatory, calculator, heritage, collections and API are preserved. The live query API remains the V4 baseline; atlas exports are static, not an expanded server query contract.

## Source review and next experiments
See labs/atlas/atlas.json for the six exact URLs, source types, paraphrases and limitations. Initial reference/abstract review 2 December 2026. Sources span UNESCO, a precession paper, IPCC, Oxford ETCSL, an experimental neuroscience article and a philosophical argument. Do not conflate literary, mathematical, empirical and philosophical evidence. No new archaeological dataset, proper-motion correction, statistical significance claim, independently validated astronomy or experimental proof of simulation. Proposed tests are research plans, not executed results. Operation 43,200 remains exploratory. Further work needs primary excavation and survey datasets, multi-epoch astronomical checks, local sea-level reconstructions, textual variants, experimental replication and explicit falsification criteria.

## Reproduce
From repository root:
```sh
python3 labs/atlas/atlas.py
python3 labs/atlas/atlas.py --graph
python3 -m unittest discover -s labs/atlas -v
npm run test:research
npm run check
npm run test:browser
```
Six new atlas tests supplement the 49 prior tests, plus existing public output tests extended for atlas data, and a new browser test in both projects. The engineering workflow includes atlas regressions, Docker smoke and Bicep compilation. Verify actual results at the exact head before release. No new paid infrastructure, transactions, private orchestration dispatch or credentials.

## Publication
Keep PR #42 and #43 independent. After preceding eligible releases, reconcile this candidate onto current main with normal protection, CI and deployment checks; verify production revision and all four new atlas routes. Respect Vercel quota; do not bypass gates. Retain historical evidence and the original graph/API contract. Public visibility does not establish independent expertise, scientific findings, or customer demand.
