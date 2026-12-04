# Cosmic Address Laboratory — synthetic research candidate (4 December 2026)

A bounded, reproducible educational extension of Project Genesis Observatory, inspired by the separate V7 dual-key research prototype. The public lab uses only Python's standard library and precomputed static outputs; no private data, external runtime service or new authority.

## Model
- Local reference: a direction measured in a terrestrial frame. Cardinal alignment is not a unique location identifier.
- External candidates: eight synthetic pulsar directions/periods and four idealized periodic event phases.
- Finite Bayesian model: uniform prior over 81 discrete position/clock candidates and 36,525 candidate days; likelihood is a wrapped Gaussian density in phase cycles. The null is independent uniform phases. Candidate posterior and model posterior are distinct.
- The joint probability is a product only under stipulated independent component hypotheses and data. Prior is 1% for each model. A four-hour rotational uncertainty cannot be removed by a precise cosmic clock alone; the illustrative surface phase is explicitly supplied.
- One generated example and mixed random controls are demonstrations, not measured error rates. The model does not infer an ancient event, a historical key, intentional construction, or an actual extraterrestrial signal.

## Reproduce
`python3 labs/observatory/cosmic_address.py`
`python3 -m unittest discover -s labs/observatory -v`
`npm run check`

The full NumPy/SciPy V7 continuous inverse solver is separate research; this candidate ports its finite hypothesis-testing concepts, not its complete implementation or reported simulation statistics. Future integration requires verified catalogue provenance, covariance, real ephemerides, calibrated nulls, off-grid tests and independent review. The project retains its historical evidence labels and existing deployment gates.

## Scientific context
- Bailer-Jones, *Lost in space? Relativistic interstellar navigation using an astrometric star catalogue* (2021), https://arxiv.org/abs/2103.10389
- NASA, SEXTANT pulsar navigation demonstration, https://www.nasa.gov/centers-and-facilities/goddard/nasa-team-first-to-demonstrate-x-ray-navigation-in-space/
- IERS Conventions, Earth rotation and terrestrial/celestial systems, https://iers-conventions.obspm.fr/

These are background references, not evidence of a connection to ancient Giza.
