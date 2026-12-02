# Genesis public research release — V1–V4 integration
2 December 2026. Owning Sky Tablet source base 8fbcaa555c52e965487427812ed3fbef8a56e30c. This candidate brings the research tools into the existing Sky Tablet public site. It does not introduce a new product, paid account, merchant transaction, private data transfer or ORQEVIA runtime exposure.

## Public destinations (intended routes, not deployment receipts)
- /research/index.html — shared research entrance
- /research/evidence.html — Operation 43,200 evidence registry
- /research/graph.html — interactive knowledge graph
- /research/observatory.html — interactive mean celestial pole timeline
- /research/api.html — public data and query contract
- /research/data/index.json — static manifest; four public JSON resources
- /api/research?resource=claims (also graph, experiment, observatory, manifest) — proposed Vercel Python function, locally tested handler; runtime bundling and production acceptance pending.

The static build invokes the standard-library Python generator. No source database, secrets, private execution, logs, internal notes or other unreviewed files are copied into the public output. Only the explicit five pages, five JSON resources and astronomy attribution notice are generated. Public inputs are the existing versioned research seed and numerical models. The public function exposes those same records, no writes, authentication credentials, outbound calls or AI execution. It is separate from the local loopback HTTP server. Public access consumes hosting capacity; static snapshots remain the primary no-compute fallback. The existing Vercel plan and limits must be respected; no paid upgrade or bypass.

## Verification
Run npm run test:research and npm run check in the owning repository. The four research suites contain 42 tests (15 evidence, 7 observatory, 13 local API, 7 public output/HTTP adapter). Local Python regression and adapter tests passed. The existing browser regression, whole-site build, Vercel runtime packaging, production verification and physical-device checks remain separate. The build now requires Python 3 with SQLite support, in addition to the existing Node environment. Do not publish until required checks and build are accepted. Verify actual HTTP statuses, correct revision, data relationships, timeline controls, API method rejections and sitemap links after publication; no test submissions to real external recipients.

## Cloud and interoperability progression
The repository exposes the practical engineering source, Docker configuration, tests and documented limitations. The Docker image still requires a real container build/run; Azure infrastructure design and ORQEVIA bounded integration remain prospective. No private agent, internal workspace, personal study record, secret or credential is made public. Educational collections remain non-transactional concepts. Research hypotheses and fixed-star astronomy limitations stay visible. Six graph programmes remain empty; no invented evidence. Current source and production revisions are separate from scientific acceptance.

Release order: preserve existing pending #41, reconcile overlapping README changes if needed, verify the exact public research PR and required checks. Existing Authority Engine publication should link to the owning site only when the research routes are observed. Never treat GitHub source visibility as a public runtime receipt.
