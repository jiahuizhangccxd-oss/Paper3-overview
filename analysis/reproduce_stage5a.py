"""Check the Stage 5A snapshot using Python 3.9+ and repository tables.

Optional argument: the upstream Part 6 tta.csv pinned in reproduce_stage2c.py.
The rank checks cover IDs and years, not bibliographic completeness.
"""
import sys
from collections import Counter
from decimal import Decimal as D, ROUND_HALF_UP
from itertools import product
from statistics import mean

from reproduce_stage2c import ORDERS, PAIRS, RULES, load_cells, contrast
from reproduce_stage3c import read


def check(actual, expected):
    if actual != expected:
        raise ValueError(f"Found {actual!r}, expected {expected!r}")


def ieee():
    rows = list(read("stage5a_ieee.csv"))
    check(len(rows), 308)
    check(len({r["ieee_id"] for r in rows}), 308)
    for field, size, kept, digest in [
        ("x02_rank", 284, 283, 98455652), ("x03_rank", 27, 19, 434726997)
    ]:
        batch = [r for r in rows if r[field]]
        check(sorted(int(r[field]) for r in batch), list(range(1, size + 1)))
        check(sum(2020 <= int(r["year"]) <= 2026 for r in batch), kept)
        check(sum(int(r[field]) * (int(r["ieee_id"]) + 37 * int(r["year"]))
                  for r in batch) % 1000000007, digest)
    check({r["ieee_id"] for r in rows if r["x02_rank"] and r["x03_rank"]},
          {"11703767", "11737673", "11567749"})
    kept = [r for r in rows if 2020 <= int(r["year"]) <= 2026]
    check(len(kept), 299)
    old = {(r["ieee_id"], r["rank"], r["year"]) for r in read("stage3c_x01b.csv")}
    check(len(old), 40)
    check({(r["ieee_id"], r["x01b_rank"], r["year"]) for r in kept if r["x01b_rank"]}, old)
    check(sum(r["status"].startswith("与早期候选同题") for r in kept), 5)
    check(sum(not r["title"] for r in kept), 243)
    print("IEEE: 311 positions, 308 IDs, 299 in range, 40 X01b, 5 title links, 243 missing titles")


def loads():
    rows = [r for r in read("stage2b_comparisons.csv") if r["stage_id"] == "A16"]
    check(len(rows), 72)
    for group, loads_nm, expected in [
        ("UC", ("20Nm", "30Nm"), ("-8.42", "5.67")),
        ("KC", ("15Nm", "40Nm"), ("-13.30", "1.69"))
    ]:
        strata = {"_".join(x) for x in product(("30%", "50%", "70%"), ("DE", "SE", "VU"), loads_nm)}
        for method, positive, result in zip(("Without Replay", "Proposed"), (11, 18), expected):
            data = [r for r in rows if r["protocol_id"] == "A16-" + group and r["comparison"] == method]
            check({r["stratum"] for r in data}, strata)
            check(len(data), 18)
            diffs = []
            for r in data:
                check(r["reference"], "Frozen DANN")
                d = D(r["comparison_pct"]) - D(r["reference_pct"])
                check(d, D(r["delta_pp"]))
                diffs.append(d)
            check(sum(d > 0 for d in diffs), positive)
            check(mean(diffs).quantize(D(".01"), rounding=ROUND_HALF_UP), D(result))
            print(group, method, positive, "/18", result, "pp")


def sensitivity(path):
    cells = load_cells(path) if path else None
    rows = [r for r in read("stage2c_fd.csv") if r["domain_pair"] != "Mean"]
    check(len(rows), 80)
    check({(r["order"], r["domain_pair"], r["rule"]) for r in rows},
          set(product(ORDERS, PAIRS, RULES[1:])))
    counts, directions, limits = Counter(), Counter(), Counter()
    for row in rows:
        pair = row["domain_pair"]
        stats = tuple(D(row[k]) for k in ("plain_gain", "shift_gain", "interaction", "adapted_gap"))
        if cells is not None:
            raw = contrast(cells, row["order"], row["rule"], [pair])[4:]
            check(tuple(x.quantize(D(".0001"), rounding=ROUND_HALF_UP) for x in raw), stats)
            stats = raw
        a, b, interaction, endpoint = stats
        flip, disagree = a * b < 0, interaction * endpoint < 0
        counts[flip, disagree] += 1
        if flip:
            check(a > 0, True)
            directions[pair] += 1
            for cutoff in (0.5, 1, 2):
                limits[cutoff] += int(min(abs(a), abs(b)) > D(str(cutoff)))
    check(counts, {(True, True): 3, (True, False): 11, (False, True): 15, (False, False): 51})
    check(directions, {"0to1": 4, "0to3": 4, "3to2": 3, "1to2": 2, "3to0": 1})
    check(limits, {0.5: 11, 1: 10, 2: 8})
    print("C09:", counts, directions, limits)


if __name__ == "__main__":
    ieee()
    loads()
    sensitivity(sys.argv[1] if len(sys.argv) > 1 else None)
