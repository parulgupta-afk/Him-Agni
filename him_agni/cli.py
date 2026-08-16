import argparse
from .pipeline import run_phase1

def main():
    parser = argparse.ArgumentParser(description="Him-Agni Phase 1")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("run-phase1")
    p.add_argument("--date", default=None)
    args = parser.parse_args()

    result = run_phase1(args.date)
    print(f"Phase 1 status: {result['status']}")
    print(f"Cube: {result['cube_path']}")
    if result["failed_jobs"]:
        print("Failed jobs:", ", ".join(result["failed_jobs"]))
        raise SystemExit(1)

if __name__ == "__main__":
    main()
