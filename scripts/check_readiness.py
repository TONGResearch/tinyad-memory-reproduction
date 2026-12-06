"""Check preparation configuration without claiming an experiment passed."""
import argparse
import importlib.util
import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("evidence", root / "src/evidence.py")
evidence = importlib.util.module_from_spec(spec)
spec.loader.exec_module(evidence)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-ready", action="store_true")
    args = parser.parse_args()
    report = evidence.readiness(json.loads((root / "configs/study.json").read_text()))
    print(json.dumps(report, indent=2))
    return 2 if args.require_ready and not report["scientific_reproduction_ready"] else 0


if __name__ == "__main__":
    sys.exit(main())
