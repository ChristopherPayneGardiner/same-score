"""Count what changed in paired categorical decisions. Python 3.9+, stdlib only."""
import argparse
import csv
from collections import Counter
from pathlib import Path

FIELDS = ["case", "expected", "before", "after"]


def score(stream):
    """Require one complete paired row per case; report verdict and score changes separately."""
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != FIELDS:
        raise ValueError("expected header: " + ",".join(FIELDS))
    counts = Counter()
    seen = set()
    for line, row in enumerate(rows, 2):
        if len(row) != 4 or any(not field.strip() or field != field.strip() for field in row):
            raise ValueError(f"line {line}: require four nonempty fields without edge spaces")
        key, gold, old, new = row
        if key in seen:
            raise ValueError(f"line {line}: duplicate case id")
        seen.add(key)
        counts["n"] += 1
        counts["before"] += old == gold
        counts["after"] += new == gold
        counts["changed"] += old != new
        counts["fixed"] += old != gold == new
        counts["lost"] += old == gold != new
        counts["correct_both"] += old == new == gold
        counts["wrong_both"] += old != gold and new != gold
        counts["wrong_to_different_wrong"] += old != new and old != gold and new != gold
    if not seen:
        raise ValueError("no paired cases")
    return dict(counts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path, help="one or more paired CSV files")
    args = parser.parse_args()
    examples = Path(__file__).resolve().parent / "examples"
    files = args.files or [examples / (x + ".csv") for x in ("threshold", "stable", "assisted")]
    for path in files:
        try:
            with path.open("r", encoding="utf-8-sig", newline="") as stream:
                c = score(stream)
        except (OSError, ValueError, csv.Error) as exc:
            parser.error(f"{path.name}: {exc}")
        print(path.name + ": " + ("{before}/{n} -> {after}/{n} | fixed {fixed}, lost {lost}, "
              "changed {changed}, wrong-to-different-wrong {wrong_to_different_wrong}").format(**c))


if __name__ == "__main__":
    main()
