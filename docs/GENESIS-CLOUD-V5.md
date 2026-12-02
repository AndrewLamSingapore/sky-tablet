# Genesis V5 — Cloud engineering and governed research
2 December 2026. Sky Tablet source candidate based on public research PR #42 at 2fa0ce62e215f8611d1f7b69893958f28a56b71f. ORQEVIA canonical source reviewed at 2bebfe715e89918ea6bc83061fbebb6b695a7998. No current ORQEVIA runtime acceptance or new execution permissions are inferred. The V5 branch is stacked on the frozen public release, not a replacement for it.

## Repeatable recovery and research handoff
Run from repository root (Python 3 standard library):
```sh
python3 labs/operations/operations.py recover ./genesis-recovery-drill
python3 labs/operations/operations.py handoff '{"version":1,"resource":"observatory","params":{"epoch":"-2500"}}'
python3 -m unittest discover -s labs/operations -v
```
The recovery drill creates a new directory, takes a SQLite backup of the public seed, checks integrity, restores to a new database and compares the logical graph hash. It never replaces an existing database. The receipt records hashes and scope; it is not a production disaster recovery receipt. Backups remain local and should not be committed. The handoff accepts only four deterministic public research resources (claims, graph, experiment, observatory), bounded string parameters and version 1; it makes no network request or private agent dispatch. This is a Sky Tablet candidate adapter, not an ORQEVIA contract. Before real integration, review ORQEVIA's task and artifact schemas, authorization, runtime identity, resource limits and approved transport; test on an authorized host and record actual outcomes.

## Container and CI exercise
```sh
bash labs/operations/container-smoke.sh
```
The script builds the existing API image locally, starts an isolated non-root, read-only container on an ephemeral loopback port, checks health, graph size, rejection of writes and container settings, then removes only that test container. No registry push, cloud credentials or production deployment. Docker base image tag is mutable; use an independently reviewed digest for an immutable release. Docker and Bicep CLI are absent from the local verification environment. The CI job is intended to verify them independently; a workflow definition is not a completed run.

## Azure design
The Bicep file describes an isolated storage account with public network and shared-key access disabled, HTTPS enforced and TLS 1.2 minimum. It is a learning example, deliberately not a usable public backend: private network access, managed identity and explicit RBAC, backup retention, cost controls and recovery need a separately reviewed design and approved sandbox before deployment. No Azure account, role, public endpoint or billable resource is created. Compile only using `az bicep build --file labs/operations/archive.bicep --stdout` when the compiler is available. Reference: https://learn.microsoft.com/en-us/azure/templates/microsoft.storage/2023-01-01/storageaccounts and https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/bicep-cli .

## Acceptance
49 local Python tests passed (42 prior + 7 operations). Recovery verification and deterministic request evaluation are local scope. CI, Docker build/run, Bicep compilation and actual cloud/runtime integration must be reported from observed results. Public GitHub source is available; public website publication and live API are gated separately. No extra hosting or spend. Keep historical releases, no private records or credentials in public outputs.
