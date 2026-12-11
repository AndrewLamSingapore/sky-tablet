# lam-core compatibility pilot (test-only)

This pilot uses a full immutable source commit from the package candidate. No existing runtime, production dependency, generated content or release is changed.

In a disposable environment from the repository root:
```sh
python -m pip install -r engineering/lam-core-pilot/requirements.txt
python -m unittest discover -s engineering/lam-core-pilot -v
python -m unittest discover -s labs/evidence -v
```

The text checks compare actual registry behavior with the candidate for JSON input categories, including preservation of valid whitespace. Numeric validation is not a drop-in replacement: the registry accepts boolean values at its Python function boundary, while lam-core rejects them. Derived range checks remain domain-owned. Decimal and custom numeric types require separate compatibility review. Do not migrate until package distribution and existing integration checks pass. This pilot does not close the migration or deployment gate.
