# lam-core controlled compatibility and adoption candidate

The default registry remains standalone and uses only the Python standard library. No package is installed or imported automatically by the application. For internal evaluation, CI rebuilds the wheel from immutable foundation commit `e3528ad522219da96e1a9e9eb378c47b80771e33` using pinned build inputs, then installs offline using the SHA-256 in requirements.txt. The source, wheel hash and procedure are recorded in [the compatibility workflow](../../.github/workflows/lam-core-pilot.yml).

In an isolated environment with the qualified wheel already available in a trusted local directory:

```sh
python -m pip install --no-index --no-deps --require-hashes --find-links /path/to/verified-wheel -r engineering/lam-core-pilot/requirements.txt
python -m pip check
SKY_TABLET_LAM_CORE_ENABLED=1 python -m unittest discover -s engineering/lam-core-pilot -v
SKY_TABLET_LAM_CORE_ENABLED=1 python -m unittest discover -s labs/evidence -v
python -S -m unittest discover -s labs/evidence -v
```

Enable `SKY_TABLET_LAM_CORE_ENABLED=1` only in a controlled environment after hash verification. The runtime flag is not a cryptographic attestation of the installed environment. A missing, disabled or different-version package uses the existing standalone predicate. Numeric behavior is unchanged. Unset the flag to roll back to standalone behavior.

Internal source qualification only: no external distribution or license grant, no production package installation, no cost savings or deployment claim.
