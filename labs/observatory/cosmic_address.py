"""Bounded synthetic dual-key experiment. No historical or observed astronomy.

Finite candidate grids; exact normalized posterior over each discrete grid.
No third-party runtime dependencies. Not the full SciPy V7 inverse solver.
"""
import itertools
import math
import random

C = 299792.458
PERIODS = (0.0031, 0.0047, 0.0063, 0.0089, 0.0029, 0.0053, 0.0077, 0.0091)
EVENT_PERIODS = (29.53059, 365.2422, 6798.38, 583.92)
EVENT_ORIGINS = (0.13, 0.37, 0.61, 0.83)
DIRECTIONS = tuple(tuple(x/math.sqrt(sum(y*y for y in v)) for x in v)
                   for v in ((1,0,0),(0,1,0),(0,0,1),(-1,-1,-1),
                             (1,2,-1),(-2,1,1),(1,-2,2),(-1,2,3)))
STATES = tuple(itertools.product((-600.,0.,600.), repeat=3))
STATES = tuple((*r, t) for r in STATES for t in (-.002,0.,.002))
DAYS = tuple(range(36525))
# Explicit numerical domain for the synthetic experiment, not a physical limit.
MIN_PHASE_SIGMA = 1e-12

def _finite_number(value):
    if type(value) not in (int, float):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False

def _unit_phase(value):
    return _finite_number(value) and 0 <= value <= 1

def wrap(x, period=1.0):
    return (x+period/2) % period-period/2

def logsumexp(values):
    m=max(values)
    return m+math.log(math.fsum(math.exp(v-m) for v in values))

def _phase_normalizer(sigma):
    if not _finite_number(sigma) or not MIN_PHASE_SIGMA <= sigma <= .1:
        raise ValueError("phase sigma must be finite and in [1e-12, 0.1]")
    return math.log(sigma*math.sqrt(2*math.pi))

def _phase_logpdf(error, sigma, normalizer):
    error=wrap(error)
    return logsumexp([-0.5*((error+k)/sigma)**2 for k in (-1,0,1)])-normalizer

def phase_logpdf(error, sigma):
    if not _finite_number(error):
        raise ValueError("phase error must be finite")
    return _phase_logpdf(error, sigma, _phase_normalizer(sigma))

def pulse_signature(state):
    x,y,z,t=state
    return tuple(((a*x+b*y+c*z)/C+t)/p % 1
                 for (a,b,c),p in zip(DIRECTIONS,PERIODS))

def event_signature(day):
    return tuple((day/p+o)%1 for p,o in zip(EVENT_PERIODS,EVENT_ORIGINS))

def decode(observed, candidates, signatures, sigma):
    if not candidates or len(candidates)!=len(signatures) or not observed:
        raise ValueError("empty or mismatched candidate grid")
    if any(len(s)!=len(observed) for s in signatures):
        raise ValueError("signature length mismatch")
    if not all(_unit_phase(x) for x in observed) or any(not all(_unit_phase(x) for x in signature) for signature in signatures):
        raise ValueError("phase observations and signatures must be finite in [0, 1]")
    # The same sigma applies to every phase and every candidate. Validate and
    # compute its log normalization once, preserving all likelihood arithmetic.
    normalizer=_phase_normalizer(sigma)
    scores=[sum(_phase_logpdf(a-b,sigma,normalizer) for a,b in zip(observed,s)) for s in signatures]
    z=logsumexp(scores)
    i=max(range(len(scores)),key=scores.__getitem__)
    # Subtract the maximum before normalization. Adding log(sum) to a
    # large negative score can erase the normalization term entirely.
    relative_mass=math.fsum(math.exp(score-scores[i]) for score in scores)
    return {"best":candidates[i],"candidate_probability":1.0/relative_mass,
            "log_bayes_factor":z-math.log(len(scores)),"candidate_count":len(scores)}

def posterior(log_bf, prior=.01):
    if not _finite_number(log_bf):
        raise ValueError("log Bayes factor must be finite")
    if not _finite_number(prior) or not 0 < prior < 1:
        raise ValueError("prior must be strictly between zero and one")
    x=log_bf+math.log(prior/(1-prior))
    return 1/(1+math.exp(-x)) if x>=0 else math.exp(x)/(1+math.exp(x))

def longitude(local_deg, earth_phase_deg=None):
    if earth_phase_deg is None:
        return None # exact rotational-phase degeneracy
    return wrap(local_deg-earth_phase_deg,360.)

def run(seed=20261204):
    rng=random.Random(seed)
    state=STATES[rng.randrange(len(STATES))]
    day=DAYS[rng.randrange(len(DAYS))]
    pulse_grid=tuple(pulse_signature(s) for s in STATES)
    event_grid=tuple(event_signature(d) for d in DAYS)
    sigma_p,sigma_e=.0003,.003
    pulse=tuple((x+rng.gauss(0,sigma_p))%1 for x in pulse_signature(state))
    event=tuple((x+rng.gauss(0,sigma_e))%1 for x in event_signature(day))
    p=decode(pulse,STATES,pulse_grid,sigma_p)
    e=decode(event,DAYS,event_grid,sigma_e)
    wrong_p=decode(tuple(rng.random() for _ in pulse),STATES,pulse_grid,sigma_p)
    wrong_e=decode(tuple(rng.random() for _ in event),DAYS,event_grid,sigma_e)
    def joint(a,b):
        return posterior(a["log_bayes_factor"])*posterior(b["log_bayes_factor"])
    return {"schema":1,"synthetic_only":True,"seed":seed,
            "pulse_truth":state,"event_truth_day":day,"pulse":p,"event":e,
            "joint_model_probabilities":{"both_generated":joint(p,e),
                "wrong_pulse":joint(wrong_p,e),"wrong_event":joint(p,wrong_e),
                "both_random":joint(wrong_p,wrong_e)},
            "surface_example":{"local_deg":101.8372,"assumed_earth_phase_deg":70.703,
                "longitude_deg":longitude(101.8372,70.703),
                "without_phase":longitude(101.8372)},
            "limitations":["Discrete synthetic grids; truth drawn from grid; no off-grid inverse fit.",
              "Uniform independent phase null and independent component priors (0.01 each).",
              "Fixed approximate periods; no real pulsar timing or historical ephemerides.",
              "Probability concerns stipulated models, not ancient intent or a real cosmic address.",
              "Surface example phase chosen to recover Giza; not independently measured.",
              "One random control per category is illustrative, not a false-positive rate."]}

if __name__=="__main__":
    import json
    print(json.dumps(run(),indent=2,allow_nan=False))
