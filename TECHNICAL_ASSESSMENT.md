# Technical assessment and independent reproduction

Repository: `sky-tablet` · Prepared 2026-12-09 · AI-assisted documentation, source/README inspection only; no fresh execution or independent interview certified.

## Technical description

Project Genesis research and education with evidence registry, scientific graph and an educational long-term precession model. The pole model uses polynomial and periodic terms, fixed J2000 stars and angular separation via atan2.

## Source and architecture inspection

[labs/observatory/model.py](labs/observatory/model.py): `pole`, `star_vector`, `separation`, `evaluate`; [registry](labs/evidence/registry.py); [package scripts](package.json).

Trace inputs, transformations, outputs, state ownership, dependency boundaries and error handling in the linked implementation. Review the owning README for broader architecture and deployment context.

## Clean-environment reproduction exercise

Use a fresh disposable checkout, no owner secrets or production data. Record OS, architecture, tool versions and exact commit before executing. Use the repository's documented tool versions, lockfiles and setup requirements; if unavailable, record the blocker rather than silently substituting.

```sh
git clone https://github.com/AndrewLamSingapore/sky-tablet.git
cd sky-tablet
git rev-parse HEAD
python3 labs/observatory/model.py --epoch 2000
python3 -m unittest discover -s labs/observatory -v
npm ci
npm run check
npx playwright install chromium
npm run test:browser
```

Commands are proposed from existing documentation/manifests, not a report of commands executed by the author of this assessment. Record dependency versions, exit codes, test counts and actual outputs. Do not use live accounts or production services for destructive tests.

## Independent challenge and acceptance criteria

At epoch 2000 verify the pole vector norm is approximately one and angular separation is symmetric and non-negative. Test endpoints -12000 and 16000, then 16001 and NaN; expect invalid inputs to reject. Compare numerical values to the cited ERFA fixture and report actual errors. Explain arcseconds-to-radians conversion and why fixed stars do not reconstruct a historical sky.

Pass only the exercised scope if observations match expectations; otherwise record discrepancies and reproduce failures. Preserve sanitized logs or screenshots and link the tested revision.

## Technical interview (suggested 30–45 minutes)

1. Why use atan2(norm(cross), dot) instead of acos(dot) for angular separation?
2. What is the model's Julian epoch domain and why enforce it?
3. Which reference coefficients and neglected physical effects constrain the model?
4. What does a typed evidence graph establish versus independent scientific discovery?

Require a live source walkthrough and a small modification in a disposable checkout; rerun relevant tests and explain the result. Score each answer 0 (unsupported), 1 (partial), or 2 (accurate and evidenced). Record the live exercise separately as pass/fail/not attempted. Do not use an AI-generated answer as proof of personal competence.

## Evidence and limitations

Educational model; fixed-star approximation, no independent scientific discovery or verified cloud orchestration claim.

[Public CI history](https://github.com/AndrewLamSingapore/sky-tablet/actions) is separate from this assessment. Existing CI evidence must be tied to the exact tested revision. Owner self-test, AI-assisted review, independently reproduced code and independently assessed personal competency are distinct.

## Reviewer record (not yet completed)

| Field | Result |
| --- | --- |
| Reviewer and independence | Not recorded |
| Commit / OS / dependency versions | Not recorded |
| Commands / actual outcomes / artifact links | Not executed in this assessment |
| Reproduction verdict | Not assessed |
| Interview score / live modification | Not assessed |
| Authorship and AI assistance disclosure | Confirm with candidate and commit evidence |
| Discrepancies and follow-up | Not assessed |

