"""Educational look-elsewhere controls for the fixed-star pole model."""
import math
import random

from model import MIN_EPOCH, MAX_EPOCH, STARS, pole, star_vector


def _dot(a, b):
    return max(-1., min(1., math.fsum(x*y for x, y in zip(a, b))))


def _direction(rng):
    z = rng.uniform(-1., 1.)
    a = rng.uniform(0., math.tau)
    r = math.sqrt(max(0., 1-z*z))
    return r*math.cos(a), r*math.sin(a), z


def search_control(star, start, stop, step, *, draws=1000, seed=20261211):
    """Compare fixed-epoch and scanned isotropic-direction nulls at one threshold.

    No catalogue selection, proper motion, historical intent or discovery test.
    The caller must predeclare the star, epoch range and step independently.
    """
    if not isinstance(star, str) or star not in STARS:
        raise ValueError("Unknown fixed-star example")
    if any(type(x) is not int for x in (start, stop, step, draws, seed)):
        raise ValueError("Use integer grid and simulation settings")
    if not MIN_EPOCH <= start <= stop <= MAX_EPOCH or step <= 0:
        raise ValueError("Invalid epoch grid")
    if (stop-start) % step or (stop-start)//step + 1 > 281:
        raise ValueError("Use an inclusive grid with at most 281 epochs")
    if not 1 <= draws <= 2000 or not 0 <= seed < 2**32:
        raise ValueError("Simulation bounds exceeded")
    epochs = list(range(start, stop+1, step))
    poles = [pole(epoch) for epoch in epochs]
    target = star_vector(star)
    scores = [_dot(target, p) for p in poles]
    index = max(range(len(scores)), key=scores.__getitem__)
    threshold = scores[index]
    cap = (1-threshold)/2
    fixed_hits = scan_hits = 0
    rng = random.Random(seed)
    for _ in range(draws):
        null = _direction(rng)
        fixed = _dot(null, poles[0]) >= threshold
        scanned = fixed or any(_dot(null, p) >= threshold for p in poles[1:])
        fixed_hits += fixed
        scan_hits += scanned
    return {"synthetic_null_only": True, "star": star, "epoch_grid": epochs,
            "best_grid_epoch": epochs[index],
            "minimum_separation_deg": math.degrees(math.acos(threshold)),
            "fixed_epoch_cap_probability": cap,
            "scan_union_upper_bound": min(1., len(poles)*cap),
            "fixed_null_hits": fixed_hits, "scan_null_hits": scan_hits,
            "draws": draws, "seed": seed,
            "fixed_null_smoothed_fraction": (fixed_hits+1)/(draws+1),
            "scan_null_smoothed_fraction": (scan_hits+1)/(draws+1),
            "limitations": "Isotropic synthetic directions; grid search only, "
                           "not a star catalogue, historical reconstruction, "
                           "or independent scientific significance test."}
