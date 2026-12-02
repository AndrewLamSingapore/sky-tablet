"""Local exploratory geometry lab; no network or external dependencies."""
import argparse
import json
import math

POLAR_RADIUS_KM = 6356.8
EQUATORIAL_CIRCUMFERENCE_KM = 40075.0

def compare(height_m, side_m, scale):
    values = (height_m, side_m, scale)
    if not all(math.isfinite(v) and v > 0 for v in values):
        raise ValueError("All inputs must be finite positive numbers")
    radius = height_m * scale / 1000
    circumference = 4 * side_m * scale / 1000
    if not all(math.isfinite(v) for v in (radius, circumference)):
        raise ValueError("Computed values exceed supported numeric range")
    return {
        "scaled_height_km": radius,
        "scaled_perimeter_km": circumference,
        "polar_radius_difference_percent": abs(radius / POLAR_RADIUS_KM - 1) * 100,
        "equatorial_circumference_difference_percent": abs(circumference / EQUATORIAL_CIRCUMFERENCE_KM - 1) * 100,
        "limitation": "Illustrative dimensions; numerical proximity does not establish ancient intent."
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--height", type=float, default=146.5, help="height in metres")
    parser.add_argument("--side", type=float, default=230.3, help="mean base side in metres")
    parser.add_argument("--scale", type=float, default=43200)
    args = parser.parse_args()
    try:
        result = compare(args.height, args.side, args.scale)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps({"inputs": vars(args), **result}, indent=2, allow_nan=False))

if __name__ == "__main__":
    main()
