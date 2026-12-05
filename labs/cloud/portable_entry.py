"""Portable research runner; all experiments are illustrative or synthetic."""
import argparse
import json
import math

from pyramid_lab import compare, POLAR_RADIUS_KM, EQUATORIAL_CIRCUMFERENCE_KM
from cosmic_address import run


def main():
    parser = argparse.ArgumentParser(description="Project Genesis | 本地科学实验室 — synthetic and exploratory research")
    commands = parser.add_subparsers(dest="experiment", required=True)
    geometry = commands.add_parser("geometry", help="Exploratory geometry | 几何实验")
    geometry.add_argument("--height", type=float, default=146.5)
    geometry.add_argument("--side", type=float, default=230.3)
    geometry.add_argument("--scale", type=float, default=43200)
    cosmic = commands.add_parser("cosmic", help="Synthetic finite-grid experiment | 合成天文实验")
    cosmic.add_argument("--seed", type=int, default=20261204)
    args = parser.parse_args()
    try:
        if args.experiment == "geometry":
            result = compare(args.height, args.side, args.scale)
            polar_scale = POLAR_RADIUS_KM * 1000 / args.height
            equatorial_scale = EQUATORIAL_CIRCUMFERENCE_KM * 1000 / (4 * args.side)
            if not all(math.isfinite(x) and x > 0 for x in (polar_scale, equatorial_scale)):
                raise ValueError("Exact-fit scales exceed supported numeric range")
            output = {
                "experiment": "geometry",
                "inputs": {"height_m": args.height, "side_m": args.side, "scale": args.scale},
                "reference_values_km": {"polar_radius": POLAR_RADIUS_KM,
                                        "equatorial_circumference": EQUATORIAL_CIRCUMFERENCE_KM},
                "result": result,
                "separately_fitted_scales": {"polar_radius": polar_scale, "equatorial_circumference": equatorial_scale},
                "evidence_class": "EXPLORATORY_NUMERICAL_COMPARISON",
                "limitation_zh": "圆整的参考尺寸与可调比例仅用于探索数值接近程度，不能证明古代建造者的意图。",
            }
        else:
            if not 0 <= args.seed <= 2**32 - 1:
                raise ValueError("Seed must be an unsigned 32-bit integer")
            output = {
                "experiment": "cosmic",
                "evidence_class": "SYNTHETIC_FINITE_GRID",
                "result": run(args.seed),
                "limitation_zh": "仅为合成有限网格实验。概率依赖指定模型、先验与人工信号；不证明真实天文地址或古代文明意图。",
            }
        print(json.dumps(output, indent=2, ensure_ascii=True, allow_nan=False))
    except (ValueError, OverflowError, ZeroDivisionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
