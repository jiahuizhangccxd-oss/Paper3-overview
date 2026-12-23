"""Study-level checks, no downloads or model execution. See stage5c.md."""
import argparse
import csv
import io
import zipfile
from collections import Counter
from decimal import Decimal as D
from itertools import product
from statistics import mean

from reproduce_stage2c import load_cells, ORDERS, PAIRS, SEEDS, AUGS, RULES
from reproduce_stage3c import read
from reproduce_stage5b import CONDITIONS, MLP, MOTOR, bounds, calibration, check


def review():
    rows = read("stage5c_review.csv")
    keys = {r["study_id"] for r in read("literature_matrix.csv")}
    codes = {r["key"] for r in read("stage5b_ieee.csv")}
    check({r["study_id"] for r in rows} - keys, {"IEEE11703767"})
    check("IEEE11703767" in codes, True)
    check(len({r["unit"] for r in rows}), len(rows))
    groups = {}
    for r in rows:
        check(all(r.values()) and None not in r, True)
        check(r["source"].startswith("https://"), True)
        check(groups.setdefault(r["study_id"], r["access"]), r["access"])
    check(len(rows), 32)
    check(Counter(groups.values()), {"全文":16, "代码":3, "前轮全文记录":2, "摘要或预览":8})
    for r in rows:
        grid = r["F0_T0_F1_T1"]
        if "3" in r["rq"]:
            check(len(grid.split("/")), 4)
        else:
            check(grid, "—")
    print("Units:", len(rows), "Studies:", len(groups), Counter(groups.values()))


def modalities():
    rows = read("stage2b_comparisons.csv")
    gaps = []
    for t in range(1, 10):
        val = {r["comparison"]: D(r["comparison_pct"]) for r in rows
               if r["stage_id"] == "A02" and r["stratum"] == f"T{t}"}
        gaps.append((val["Acoustic"] - val["Current"],
                     val["Mask acoustic"] - val["Mask current"]))
    check([(min(g), max(g)) for g in zip(*gaps)],
          [(D("3.10"), D("38.14")), (D("4.21"), D("20.96"))])
    check(all(x > 0 and y > 0 for x, y in gaps), True)
    print("A02 independent A-I / masking loss I-A:", gaps)
    diff = [D(r["delta_pp"]) for r in rows if r["protocol_id"] == "A03-motor"
            and r["stratum"] in ("T9", "T10", "T11", "T12") and r["comparison"] == "M4"]
    check(diff, list(map(D, "7.85 3.95 -7.69 -9.00".split())))
    print("A03 concat minus vibration:", diff)


def motor():
    affected = {}
    for j, name in enumerate("Tent-Full AdaContrast CoTTA DPLOT SURGEON OAFD".split(), 1):
        d = [(row[j] - row[0]) for row in MOTOR[8:13]]
        if d[4] > 0 and d[3] < 0:
            check(d[0] > 0 and d[1] < 0 and d[0] + d[2] > 0, True)
            affected[name] = tuple(d[:3])
            print(name, "C1 C2 C3 ball total (pp):", *(D(x)/10 for x in d))
    check(list(affected.values()), [(86,-262,-1), (59,-215,-2), (90,-265,-2), (90,-268,-1)])
    bounds()
    for method, expected in (("Without Replay", "-25.92"), ("Proposed", "-11.38")):
        effects = [D(r["delta_pp"]) for r in read("stage2b_comparisons.csv")
                   if r["stage_id"] == "A16" and r["comparison"] == method]
        check(len(effects), len(MLP))
        low = mean(D(v)/10 for v in MLP) + mean(effects) - 100
        check(low.quantize(D("0.01")), D(expected))
        print(method, "mean identification interval (pp):", low, low+100)


def overlap(path):
    import numpy as np
    calibration(path)  # Also check original pairing keys and published precision.
    with zipfile.ZipFile(path) as z:
        name, = [n for n in z.namelist() if n.replace(chr(92), "/") ==
                 "tables/paderborn_calibrated_policy_probe.csv"]
        rows = list(csv.DictReader(io.StringIO(z.read(name).decode("utf-8-sig"))))
    rates = {}
    for r in rows:
        key = (int(r["BufferWindows"]), r["HeldOutCondition"], int(r["Repeat"]))
        rates.setdefault(key, []).append(D(r["MissedFault"]))
    # Record order in run_paderborn_ordered_calibration_validation.py.
    order = [160*b + 8*i + w for i,b,w in product(range(20), range(3), range(8))]
    check(sorted(order), list(range(480)))
    for n in (24,48,96,192):
        check({i//8 for i in order[:n]} & {i//8 for i in order[n:]}, set())
    for n, expected in [(24,(112,13880,168)), (48,(176,22592,264)), (96,(264,30560,352))]:
        counts = []
        for fold, condition in enumerate(CONDITIONS):
            for rep in range(25):
                rng = np.random.default_rng(20260609 + fold*1000 + n*10 + rep)
                p = rng.permutation(480)
                check(len(set(p[:n]) & set(p[n:])), 0)
                counts.append(int(np.isin(p[n:]//8, p[:n]//8).sum()))
                faults = int((p[n:] >= 160).sum())
                reported = rates[n, condition, rep]
                check(len(reported), 2)
                for rate in reported:
                    check(abs(rate - round(rate*faults)/D(faults)) <= D("0.000005"), True)
        check((min(counts),sum(counts),max(counts)), expected)
        print("G01", n, "min/total/max", expected, "shared %", mean(counts)*100/(480-n))


def signs(path):
    cells = load_cells(path)
    counts = Counter()
    for order, pair, rule in product(ORDERS, PAIRS, RULES[1:]):
        diffs = []
        for s in SEEDS:
            f0,t0,f1,t1 = (cells[order,pair,s,a,u] for a,u in product(AUGS,("none",rule)))
            diffs.append((t1-f1)-(t0-f0))
        counts[rule, "+" if min(diffs)>0 else "-" if max(diffs)<0 else "other"] += 1
    for rule, expected in zip(RULES[1:], [(9,20,11),(9,19,12)]):
        check(tuple(counts[rule,k] for k in ("+","-","other")), expected)
    print("C09 seed-wise interaction signs:", counts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--s1", help="Bian et al. ZIP, requires NumPy")
    parser.add_argument("--fd", help="Simhaa Part 6 tta.csv")
    args = parser.parse_args()
    review()
    modalities()
    motor()
    if args.s1:
        overlap(args.s1)
    if args.fd:
        signs(args.fd)
