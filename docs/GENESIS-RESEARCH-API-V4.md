# Genesis Research API V4 — local engineering release
2 December 2026. Extends V3 at f5136116303f78fae2ad470d95e664861c94a08b on the existing isolated research branch. No changes to pending production PR #41 or live hosting. HTTP contract version 1.0.0; Sky Tablet retains domain ownership. ORQEVIA integration is prospective only.

Run from repository root with Python 3.13:
```sh
python3 labs/api/server.py
# In another terminal:
curl http://127.0.0.1:8765/health
curl http://127.0.0.1:8765/v1
curl 'http://127.0.0.1:8765/v1/claims?q=Keenan'
curl 'http://127.0.0.1:8765/v1/graph?node=C01&depth=2'
curl 'http://127.0.0.1:8765/v1/experiment?scale=43200'
curl 'http://127.0.0.1:8765/v1/observatory?epoch=-2500'
```
Stop with Ctrl+C. Six read-only routes; GET and HEAD only. The service builds an in-memory SQLite snapshot from versioned seed, validates integrity and foreign keys, then projects claims and graph. No record mutation, outbound research requests, secrets, personal data or AI calls. Loopback default, local Host check, no cross-origin access, bounded query size and depth, numeric validation and no query logging. These are local lab controls, not authentication or production hardening. All local processes can access the snapshot. The Python HTTP server is not intended for public production traffic.

## Regressions
```sh
python3 -m unittest discover -s labs/evidence -v
python3 -m unittest discover -s labs/observatory -v
python3 -m unittest discover -s labs/api -v
```
35 tests passed locally on Python 3.13.5: 15 evidence, 7 astronomy, 13 HTTP integration. Graph includes 20 nodes and 14 edges; six programme categories remain empty. Astronomy retains fixed J2000 positions for three stars; no proper motion, nutation, local horizon reconstruction or ancient alignment claims. These tests do not establish independent scientific, learner or production acceptance.

## Container design exercise — unverified execution
```sh
docker build -f labs/api/Dockerfile -t genesis-api:lab .
docker run --rm --read-only --cap-drop=ALL --security-opt=no-new-privileges --memory=128m --cpus=0.5 -p 127.0.0.1:8765:8765 genesis-api:lab
```
Docker is unavailable in the local verification environment; build, image health and container execution remain untested. The base image tag is mutable; pin a verified digest before release. The container-internal bind is not a public network configuration. Do not expose the port externally. No cloud resource creation, deployment or expenditure. Explain GET/HEAD, status codes, query validation, SQLite constraints, JSON, process lifecycle, non-root container user, health checks and numerical limitations independently. Future Azure architecture and ORQEVIA client contract require separate review, authorization, authenticated access, resource limits and integration tests.
