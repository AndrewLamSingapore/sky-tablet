# Genesis Cloud Engineering Lab
Cross-cutting engineering and learning track for Research, Experience and Commerce. Not a fourth public business or a claim of completed certification. Azure is the learning reference platform; production hosting and sovereignty remain unchanged. ORQEVIA is the active orchestration system; no private integration is authorized. All exercises are local or design-only unless an eligible, explicitly authorized learning environment is available. No new paid resources, deployment, migration, credentials or live customer data.

## Curriculum-to-project mapping
| Track | Practical lab | Evidence / acceptance |
|---|---|---|
| Linux | Inspect repository layout, file permissions, processes, logs and local preview service | Reproducible command log; explain permissions and troubleshoot a local fault |
| Python | Operation 43,200 calculator and evidence validation | Unit tests, invalid-input cases, explicit units and limitations |
| Shell | Local health and build checks | Nonzero exit on failure; no credentials, network writes or destructive commands |
| Git | Isolated branch, changes, review and revert | Diff and test evidence; preserve canonical main and archives |
| DevOps | Review existing CI; local build and browser regressions | Exact revision, test results, failure triage and rollback procedure |
| Azure fundamentals | Design architecture and responsibility model for static site, storage, compute and networking | Diagram and justified service choices; design only |
| Azure administration | Design RBAC, managed identities, private data boundaries, monitoring and recovery exercises | Least-privilege matrix, synthetic-data scenarios, cost and risk assessment; no resource creation |
| Infrastructure automation | Author and review declarative templates in a local lab | Syntax/validation evidence; no apply or deployment |
| Cloud security/FinOps | Threat model, access and cost budgets, recovery drill | No secrets in Git or logs; zero unapproved spend, data migration or public access |

## First local practical: Operation 43,200
Run from repository root:
```sh
python3 labs/cloud/pyramid_lab.py --height 146.5 --side 230.3 --scale 43200
python3 -m unittest discover -s labs/cloud -p 'test_*.py'
```
Standard-library only. Outputs are exploratory geometric comparisons using rounded assumptions, not evidence of ancient intent. Store inputs, units, output and source revision in a learning log. Compare with the browser calculator. No external service or data transfer.

## Learning evidence
For every lab record: objective, environment, input and source revision, commands, expected/actual results, tests, failure diagnosis, security/cost impact, and what the learner can explain independently. Distinguish guided work, independently demonstrated skill and course/certification status. Do not publish enrollment records, private course material, personal data or unsupported credentials.

## Progression
1. Local Linux, Python, shell, Git.
2. CI/CD and release discipline in an isolated branch; respect the existing release freeze.
3. Azure architecture, identity, networking, storage and monitoring design using synthetic examples.
4. Infrastructure automation and recovery exercises locally, then explicitly approved course sandboxes if available.
5. Optional bounded ORQEVIA interface evaluation after its owning contract is verified; no live cross-product claims.
6. Publish sanitized engineering evidence only after review; portfolio and production status remain independently verified.

Official learning reference: https://learn.microsoft.com/training/azure/ . Verify certification requirements with the provider; this lab is not accredited coursework or a certification substitute.
