import argparse
from .alignment.temporal import parse_daily_date
from .pipeline import run_phase1
def main():
    parser = argparse.ArgumentParser(description="Him-Agni Phase 1")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("run-phase1")
    p.add_argument("--date", default=None)
    args = parser.parse_args()
    if args.date is not None:
        parse_daily_date(args.date)
    result = run_phase1(args.date)
    print(f"Status: {result['status']}")
    print(f"Cube: {result.get('cube_path')}")
    if result.get("failed_jobs"):
        print("Failed:", ", ".join(result["failed_jobs"]))
        raise SystemExit(1)
if __name__ == "__main__":
    main()
