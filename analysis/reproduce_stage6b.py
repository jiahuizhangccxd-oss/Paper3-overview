"""Stage 6B reviewer checks on the three original C09 files (no training).

Run from the repository root. See stage6b.md for exact input versions.
"""
import argparse
import csv
import re
from collections import Counter
import hashlib
from decimal import Decimal as D
from itertools import product
from pathlib import Path
from statistics import mean

from reproduce_stage2c import AUGS, PAIRS, RULES, ORDERS
from reproduce_stage3c import ROOT, read
from reproduce_stage5b import check, DATA

SHA256 = (
    "74454036da6b25cb0f2036eb158452dac946e975f3444a90797ea7a057089268",
    "a72052f4488f493995b5d316c2e22bcdf550409b955d210936c309560825f1b1",
    "7403d9430484276bbdf7749cdd1b3261e6c9e8c3aca2d37b07b0e1fee21bb981",
)
TWO = ("iid", "sorted")
THREE = TWO + ("dir0.1",)


def load(path, index):
    p = Path(path)
    check(hashlib.sha256(p.read_bytes()).hexdigest(), SHA256[index])
    cells = {}
    with p.open(encoding="utf-8", newline="") as stream:
        for r in csv.DictReader(stream):
            if (r["dataset"], r["backbone"], r["method"], r["train_norm"], r["hp"]) != (
                "FD", "CNN", "NO_ADAPT", "src", "default"
            ):
                continue
            if index and r["stream"] != "test":
                continue
            if r["batch_size"] not in ("16", "64") or r["rule"] not in RULES:
                continue
            if index:
                check(r["n_windows"], "901")
            key = (int(r["batch_size"]), r["order"], r["scenario"], int(r["seed"]),
                   r["aug"], r["rule"])
            check(key in cells, False)
            cells[key] = D(r["f1"])
    orders = ORDERS if index == 0 else THREE
    seeds = range(3, 5) if index == 2 else range(3)
    expected = set(product([16], orders, PAIRS, seeds, AUGS, RULES))
    expected.update(product([64], TWO, PAIRS, seeds, AUGS, RULES))
    check(set(cells), expected)
    return cells


def compare(data, batch, orders, n):
    flips, repeated, endpoint = set(), set(), set()
    for key in product(orders, PAIRS, RULES[1:]):
        o, p, rule = key
        triples = []
        for seed in range(n):
            f0,t0,f1,t1 = (data[batch,o,p,seed,a,r]
                           for a,r in product(AUGS, ("none",rule)))
            triples.append((t0-f0, t1-f1, t1-t0))
        d0, d1, gap = map(mean, zip(*triples))
        if d0*d1 < 0:
            flips.add(key)
            if all(x*d0 > 0 and y*d1 > 0 for x,y,_ in triples):
                repeated.add(key)
        if key == ("iid","3to2","tent") and batch == 16:
            print("3->2 iid Tent endpoint gap", n, gap)
        if gap*(d1-d0) < 0:
            endpoint.add(key)
    stats = (len(flips),len(repeated),len(endpoint))
    print(batch, orders, n, "pairs", 20*len(orders),
          "opposite gains, consistent in each seed, endpoint vs interaction", stats)
    return flips, stats


def inventory():
    matrix = read("literature_matrix.csv")
    review = read("stage5c_review.csv")
    draft = (ROOT / "paper/draft/main.md").read_text(encoding="utf-8")
    cites = set(re.findall(r"@([A-Za-z0-9_:-]+)", draft))
    known = {r["study_id"] for r in matrix}
    checked = {r["study_id"] for r in review}
    print("Matrix rows, studies, pending rows, studies without named protocol:",
          len(matrix),len(known),sum(r["protocol_id"]=="Pending" for r in matrix),
          len(known-{r["study_id"] for r in matrix if r["protocol_id"]!="Pending"}))
    print("Cited, in matrix, in both matrix and 5C:", len(cites),
          len(cites & known),len(cites & checked & known))
    for rq in "123":
        rows = [r for r in review if rq in r["rq"]]
        print("RQ"+rq, "units, studies:",len(rows),len({r["study_id"] for r in rows}))
    print("Complete role grids:",[r["unit"] for r in review if r["F0_T0_F1_T1"]=="有/有/有/有"])
    ieee = [r for r in read("stage5b_ieee.csv") if int(r["year"]) >= 2020]
    print("IEEE in-window", len(ieee),Counter(r["review"] for r in ieee))
    print("A queue outside 5C:",sorted(r["key"] for r in ieee
                                       if r["queue"]=="A" and r["key"] not in checked))
    delta = [D(x.split()[3]) for x in DATA.strip().splitlines()[16:20]]
    a = delta[0]
    print("G01 24-window zero weights in % (min, equal, max):",
          [100*b/(b-a) for b in (min(delta[1:]),mean(delta[1:]),max(delta[1:]))])


def main(paths):
    inventory()
    p6, early, late = [load(p,i) for i,p in enumerate(paths)]
    check({k:p6[k] for k in early}, early)
    check(len(early), 900)
    seven = {**early, **late}
    check(len(seven), 1500)
    print("Part 6 and Part 7 agree on 900 common cells")
    check(compare(p6, 16, ORDERS, 3)[1], (14,4,18))
    left, s3 = compare(p6, 16, THREE, 3)
    right, s5 = compare(seven, 16, THREE, 5)
    check((s3,s5,len(left & right)), ((12,2,12),(12,0,14),7))
    print("Seed overlap", sorted(left & right))
    print("Only three seeds", sorted(left-right))
    print("Only five seeds", sorted(right-left))
    small, s16 = compare(seven, 16, TWO, 5)
    large, s64 = compare(seven, 64, TWO, 5)
    check((s16,s64,len(small & large)), ((6,0,9),(9,2,6),4))
    print("Batch overlap", sorted(small & large))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("part6")
    cli.add_argument("part7_012")
    cli.add_argument("part7_34")
    args = cli.parse_args()
    main((args.part6,args.part7_012,args.part7_34))
