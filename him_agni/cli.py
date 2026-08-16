from __future__ import annotations

import argparse
from pathlib import Path

from him_agni.config import load_config
from him_agni.data_cube.builder import build_daily_cube
from him_agni.ingestion.runner import run_jobs


def run_phase1(args: argparse.Namespace) -> int:
    config = load_config(args.config)
    date = args.date or config.processing.default_date
    output_root = Path(args.output)
    results = run_jobs(config, date, output_root)
    outputs = [output for result in results for output in result.outputs]
    failed = [result for result in results if result.status != "SUCCESS"]
    cube_path = build_daily_cube(config, date, outputs, output_root)

    for result in results:
        print(f"{result.job}: {result.status} ({len(result.outputs)} layers)")
        if result.error:
            print(f"  {result.error}")
    print(f"Cube: {cube_path}")
    return 1 if failed else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="him-agni")
    subparsers = parser.add_subparsers(dest="command", required=True)
    run_parser = subparsers.add_parser("run-phase1")
    run_parser.add_argument("--config", default="config/regions.yaml")
    run_parser.add_argument("--date", default=None)
    run_parser.add_argument("--output", default="data")
    run_parser.set_defaults(func=run_phase1)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
