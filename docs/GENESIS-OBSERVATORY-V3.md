# Genesis Observatory V3 — mean-pole research lab
2 December 2026. Extends the isolated Genesis V2 branch (prior revision a93b60a154860f41c26aa6f1030dd343220d819d). Sky Tablet owns the astronomical experiment. Existing production candidate PR #41 remains separate. No production or private orchestration changes.

## Reproduce
Python 3 standard library, repository root:
```sh
python3 -m unittest discover -s labs/observatory -v
python3 labs/observatory/model.py --epoch -2500
python3 -m unittest discover -s labs/evidence -v
```
Seven astronomy tests passed locally; fifteen existing evidence tests passed separately. The ERFA reference fixture at Julian epoch -2500 agrees to 1e-14 per vector component. This is numerical implementation verification against a published regression fixture, not independent observational validation.

## Sources and method
Vondrak, Capitaine & Wallace (2011), Eq. 9 / Table 2: https://doi.org/10.1051/0004-6361/201117274 . Coefficients and benchmark referenced from https://github.com/liberfa/erfa/blob/master/src/ltpequ.c and https://github.com/liberfa/erfa/blob/master/src/t_erfa_c.c ; attribution and license at labs/observatory/NOTICE. Three fixed reference stars use ICRS J2000 positions from SIMBAD: https://simbad.u-strasbg.fr/simbad/sim-id?Ident=Polaris ; https://simbad.u-strasbg.fr/simbad/sim-id?Ident=Thuban ; https://simbad.u-strasbg.fr/simbad/sim-id?Ident=Vega . NASA educational context https://starchild.gsfc.nasa.gov/docs/StarChild/questions/question64.html .

The educational model computes the mean north celestial pole in J2000 axes over Julian epochs -12000 to 16000. Distances are angles from three fixed reference positions. Closest means closest of these three only. Proper motion, frame bias, nutation, local horizon, refraction, exact calendar dates and planetary ephemerides are excluded. No ancient monument alignment, astrological age boundary or intentional encoding is validated. V2 graph remains unchanged, with its existing planned programme labels; the astronomy lab is separate until reviewed records can be incorporated through a versioned schema update.

## Release boundary
The local package includes a generated offline timeline (1,121 model samples, 25-year intervals) and its generator. The model, tests, notice, preview generator and optional browser QA script are committed here. Initial Chromium startup/runtime failure was resolved in the local isolated test environment with explicit system Chromium and launch flags. Chromium 144 passed at 390px and 1440px: rendered trajectory, no horizontal overflow, four presets, angle values within display rounding, keyboard Home/End/ArrowLeft, no JavaScript errors and no network requests. QA uses in-memory HTML rendering with external requests blocked; no deployed or physical-device acceptance implied. Run `python3 labs/observatory/browser_qa.py --chromium /usr/bin/chromium` with Playwright installed in an isolated local environment. Do not use the test-only sandbox flags for production browsing. Physical-device checks, GitHub CI, public release, stellar motion and independent multi-epoch comparison remain outstanding. No extra hosting, paid services, credentials, ORQEVIA runtime integration or commercial changes. Learn and explain the vector math, unit tests and source attribution independently before presenting as a learner achievement.
