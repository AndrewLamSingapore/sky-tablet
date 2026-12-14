# Observatory look-elsewhere control (candidate)

A close alignment found after searching many epochs is not equivalent to a close alignment at one specified epoch. This local educational experiment uses the existing fixed-J2000 star model, and compares a single epoch (first grid point) to the full inclusive epoch grid, at the same threshold (the closest grid separation for the specified star).

Under an isotropic single random direction null, the fixed-epoch spherical-cap probability is (1-cos(angle))/2. The union bound over all grid points is min(1, number of points × cap probability), with no independence assumption. Monte Carlo draws use the SAME synthetic direction for every epoch, preserving the correlation within the scan. The reported smoothed fractions use (hits+1)/(draws+1); zero hits do not demonstrate zero probability. The comparison accounts only for the declared grid, not selection of star, grid, model, target, or other post-hoc choices. The first grid epoch is a comparison convention, not an independently predeclared historical date.

Run locally from the root:
```sh
python -m unittest discover -s labs/observatory -p test_search_control.py -v
PYTHONPATH=labs/observatory python -c 'from search_control import search_control; import json; print(json.dumps(search_control("Thuban", -4000, -1000, 100), indent=2))'
```

For genuine research, preregister target, epochs, grid, model, null and evaluation before examining held-out data, assess catalogue-selection and observational effects, and retain independent review. This experiment uses no observational catalogue beyond the owning fixed-star examples, no actual new measurements, and does not establish historical intent, archaeological alignment or scientific discovery. It does not change the public API or deployment. See [estate outcome validation](https://github.com/AndrewLamSingapore/AndrewLamSingapore/issues/82).
