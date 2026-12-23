"""Rebuild the C09 contrasts from the v1.0.0 Part 6 tta.csv, using Python 3."""
import csv
from collections import defaultdict
from decimal import Decimal as D, ROUND_HALF_UP
from itertools import product
from pathlib import Path
from statistics import mean
import sys

# The input is results/part6/p6_streams/tta.csv at Simhaatt/domain-adaption
# commit 76b7f768d788e8085b267efd7c5a0ddbb9cee83b. No training or network access.
ORDERS = ("iid", "dir1", "dir0.1", "sorted")
RULES = ("none", "bn_batch", "tent")
AUGS = ("none", "shift")
SEEDS = ("0", "1", "2")
PAIRS = "0to1 0to3 1to0 1to2 1to3 2to1 2to3 3to0 3to1 3to2".split()


def load_cells(path):
    cells = {}
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            if (row["dataset"], row["backbone"], row["method"], row["train_norm"],
                row["hp"], row["batch_size"]) != ("FD", "CNN", "NO_ADAPT", "src", "default", "16"):
                continue
            if row["rule"] not in RULES:
                continue
            key = tuple(row[k] for k in ("order", "scenario", "seed", "aug", "rule"))
            score = D(row["f1"])
            if key in cells or not 0 <= score <= 100:
                raise ValueError(f"Duplicate key or invalid macro-F1: {key}")
            cells[key] = score
    if set(cells) != set(product(ORDERS, PAIRS, SEEDS, AUGS, RULES)):
        raise ValueError("Unexpected pairing grid")
    for pair, seed, aug in product(PAIRS, SEEDS, AUGS):
        if len({cells[o, pair, seed, aug, "none"] for o in ORDERS}) != 1:
            raise ValueError("Frozen score differs by order")
    return cells


def contrast(cells, order, rule, pairs):
    rows = []
    for pair, seed in product(pairs, SEEDS):
        a, b, c, d = (cells[order, pair, seed, aug, r]
                      for aug, r in product(AUGS, ("none", rule)))
        rows.append((a, b, c, d, b-a, d-c, (d-c)-(b-a), d-b))
    return tuple(map(mean, zip(*rows)))


def report(cells, output):
    w = csv.writer(output, lineterminator="\n")
    w.writerow("study_id,order,rule,domain_pair,n_pair_seed,plain_frozen,plain_adapt,shift_frozen,shift_adapt,plain_gain,shift_gain,interaction,adapted_gap".split(","))
    for order, rule in product(ORDERS, RULES[1:]):
        for pair in ["Mean"] + PAIRS:
            pairs = PAIRS if pair == "Mean" else [pair]
            values = contrast(cells, order, rule, pairs)
            w.writerow(["Simhaa2026Hidden", order, rule, pair, len(pairs)*len(SEEDS)] +
                       [str(x.quantize(D("0.0001"), rounding=ROUND_HALF_UP)) for x in values])


if __name__ == "__main__":
    report(load_cells(sys.argv[1]), sys.stdout)
