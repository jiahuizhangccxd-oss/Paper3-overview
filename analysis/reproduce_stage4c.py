"""Verify Tables 6b–c with Python 3.9+. Supply Part 6 tta.csv for seed checks.

Source and pairing rules are pinned in reproduce_stage2c.py. No model is trained.
"""
import io
import sys
from collections import Counter
from decimal import Decimal as D, ROUND_HALF_UP
from itertools import product
from statistics import mean

from reproduce_stage2c import AUGS, ORDERS, PAIRS, RULES, SEEDS, load_cells, report
from reproduce_stage3c import ROOT, TABLES, read

DRAFT = (ROOT / "paper/draft/main.md").read_text(encoding="utf-8")


def table(name):
    block = DRAFT.split("**表 " + name + "　", 1)[1].split("\n\n")[1]
    return [[x.strip() for x in line.split("|")[1:-1]] for line in block.splitlines()[2:]]


def check(actual, expected):
    if actual != expected:
        raise ValueError(f"Found {actual!r}, expected {expected!r}")


def sign(x):
    return (x > 0) - (x < 0)


def check_streams(cells):
    raw = [r for r in read("stage2c_fd.csv") if r["domain_pair"] != "Mean"]
    grid = {(r["order"], r["domain_pair"], r["rule"]): r for r in raw}
    keys = set(product(ORDERS, PAIRS, RULES[1:]))
    check(len(raw), len(keys))
    check(set(grid), keys)
    if cells is not None:
        out = io.StringIO()
        report(cells, out)
        check(out.getvalue(), (TABLES / "stage2c_fd.csv").read_text(encoding="utf-8"))

    counts, repeated, gaps = Counter(), Counter(), Counter()
    for (order, pair, rule), row in grid.items():
        gains = (D(row["plain_gain"]), D(row["shift_gain"]))
        if cells is not None:
            def seed_gains(s):
                return tuple(cells[order, pair, s, a, rule] - cells[order, pair, s, a, "none"]
                             for a in AUGS)
            samples = [seed_gains(s) for s in SEEDS]
            exact = tuple(map(mean, zip(*samples)))
            check(tuple(map(sign, exact)), tuple(map(sign, gains)))
            gains = exact
        signs = tuple(map(sign, gains))
        if 0 in signs:
            raise ValueError("Table 6b requires a tie category")
        counts[rule, signs] += 1
        if cells is not None and signs[0] != signs[1]:
            if all(tuple(map(sign, s)) == signs for s in samples):
                repeated[rule] += 1
                print("Same reversal in all seeds:", order, pair, rule)
        # These two differences are distinct from the two gains counted above.
        e, i = D(row["adapted_gap"]), D(row["interaction"])
        if e * i < 0:
            gaps["higher" if e > 0 else "lower"] += 1
            gaps["both_above_one"] += int(min(abs(e), abs(i)) > 1)

    rows = table("6b")
    check(len(rows), 3)
    for line, methods in zip(rows, [(RULES[1],), (RULES[2],), RULES[1:]]):
        values = [sum(counts[m, s] for m in methods)
                  for s in [(1, 1), (-1, -1), (1, -1), (-1, 1)]]
        check(list(map(int, line[1:5])), values)
        if cells is not None:
            check(line[5], f"{sum(repeated[m] for m in methods)}/{sum(values[2:])}")
        print("6b", line[0], values)
    check(dict(gaps), {"higher": 12, "lower": 6, "both_above_one": 12})
    print("Endpoint vs interaction:", dict(gaps))
    if cells is None:
        print("Seed consistency not checked. Supply the original Part 6 tta.csv.")


def signed(x):
    return format(x.quantize(D("0.01"), rounding=ROUND_HALF_UP), "+.2f").replace("-", "−")


def check_vision():
    data = read("stage2b_comparisons.csv")
    rows = table("6c")
    check(len(rows), 4)
    for line, (stage, part) in zip(rows, product(("A45", "A46"), ("Mean", "Terra"))):
        refs = ("ERM†", "CORAL†") if stage == "A45" else ("ERM", "CORAL")
        vals = []
        for ref in refs:
            r, = [r for r in data if r["stage_id"] == stage
                  and r["stratum"] == part and r["reference"] == ref]
            vals.append((D(r["reference_pct"]), D(r["comparison_pct"])))
        (a, b), (c, d) = vals
        check(line[1:3], [f"{x:.2f} → {y:.2f}" for x, y in vals])
        check(line[3:], [signed(x) for x in (b-a, d-c, d-b, (d-c)-(b-a))])
        print("6c", stage, part, *line[3:])


if __name__ == "__main__":
    check_streams(load_cells(sys.argv[1]) if len(sys.argv) > 1 else None)
    check_vision()
