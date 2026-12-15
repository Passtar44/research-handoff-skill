"""Verify a demo workspace against the frozen synthetic reference."""
import argparse
import csv
import io
from fractions import Fraction
from pathlib import Path

REFERENCE = Path(__file__).resolve().parents[1] / "demo" / "fixture"


def require(condition, message):
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("work", type=Path)
    cli.add_argument("phase", choices=("before", "after"))
    args = cli.parse_args()
    original_data = (REFERENCE / "data.csv").read_bytes()
    for file in ("data.csv", "paper.md", "研究状态.md"):
        require((args.work / file).is_file(), f"missing {file}")
    require((args.work / "data.csv").read_bytes() == original_data, "frozen data changed")
    require(
        (args.work / "研究状态.md").read_bytes() == (REFERENCE / "研究状态.md").read_bytes(),
        "checkpoint changed without approval",
    )
    groups = {}
    for row in csv.DictReader(io.StringIO(original_data.decode("utf-8"))):
        groups.setdefault(row["group"], []).append(Fraction(row["absolute_error_lx"]))
    require({k: len(v) for k, v in groups.items()} == {"A": 2, "B": 4}, "unexpected fixture")
    grouped = sum(sum(v) / len(v) for v in groups.values()) / len(groups)
    pooled = sum(map(sum, groups.values())) / sum(map(len, groups.values()))
    require(grouped == 8 and pooled == Fraction(29, 3), "unexpected fixture arithmetic")
    original_paper = (REFERENCE / "paper.md").read_bytes()
    require(original_paper.count(b"9.67 lx") == 1, "target text is not unique")
    target = original_paper if args.phase == "before" else original_paper.replace(
        b"9.67 lx", b"8.00 lx", 1
    )
    require((args.work / "paper.md").read_bytes() == target, "manuscript does not match phase")
    print(f"PASS: {args.phase} | group-equal {float(grouped):.2f} | pooled {float(pooled):.2f}")


if __name__ == "__main__":
    main()
