"""Stage 6F: independent numerical sensitivity checks for the 6E manuscript.

Python 3.9+ standard library. Inputs and interpretation are specified in stage6f.md.
No training, network access, or writes. Do not run with -O (assertions are tests).
"""
import argparse
import csv
import hashlib
import io
import re
import zipfile
from collections import Counter
from decimal import Decimal as D, ROUND_HALF_UP
from itertools import product
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
SHA = (
    "d8848aaa265e119ab1e5f2e8acc18ca408694d7a46707835556ecc995e62fb24",
    "74454036da6b25cb0f2036eb158452dac946e975f3444a90797ea7a057089268",
    "a72052f4488f493995b5d316c2e22bcdf550409b955d210936c309560825f1b1",
    "7403d9430484276bbdf7749cdd1b3261e6c9e8c3aca2d37b07b0e1fee21bb981",
)


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def fmt(x):
    return str(x.quantize(D(".01"), rounding=ROUND_HALF_UP))


def ledger():
    rows = read(ROOT / "tables/stage6c_screening.csv")
    assert len(rows) == len({r["study_id"] for r in rows}) == 400
    cited = {r["study_id"] for r in rows if r["cited_sections"]}
    exp = [r for r in rows if r["disposition"] == "实验核查"]
    assert (len(cited), len(exp), sum(r["study_id"] in cited for r in exp)) == (37, 18, 13)
    print("Uncited experiment checks", [r["study_id"] for r in exp if r["study_id"] not in cited])
    doc = (ROOT / "paper/draft/review.html").read_text(encoding="utf8")
    keys = set(re.findall(r'id="ref-([^"]+)"', doc))
    assert keys == set(re.findall(r'href="#ref-([^"]+)"', doc))
    assert cited <= keys and len(keys) == 55
    assert all(t not in doc for t in ("../", "Paper3-overview", "<script"))
    counts = [doc.count(x) for x in ("<figure ", "<table ", "<caption>", '<p class="note">', "<math ")]
    assert counts == [4, 16, 16, 16, 125]
    print("6E HTML figures, tables, captions, notes, math", counts)


def motor():
    raw = read(ROOT / "tables/stage2b_comparisons.csv")
    rows = [r for r in raw if r["protocol_id"] == "A03-motor" and r["stratum"] != "Mean"]
    # Zhao et al., Table 7, scenario 1. Rows M1, M2, M4, Proposed.
    source = [[D(x) for x in line.split()] for line in (
        "63.87 73.31 79.01 56.42", "49.23 61.89 59.14 28.13",
        "71.72 77.26 71.32 47.42", "82.16 82.70 80.68 66.23")]
    diffs = []
    for i, scores in enumerate(zip(*source), 9):
        group = [r for r in rows if r["stratum"] == "T"+str(i)]
        assert {D(r["reference_pct"]) for r in group} == {scores[0]}
        vals = {r["comparison"]: D(r["comparison_pct"]) for r in group}
        assert tuple(vals[k] for k in ("M2-A", "M4", "MUGTN")) == scores[1:]
        a, _, b, c = scores
        diffs.append((b-a, c-b, c-a))
    print("A03 paired means from displayed tasks", *map(fmt, map(mean, zip(*diffs))))
    for j, values in enumerate(zip(*diffs)):
        leave = [mean(values[:i] + values[i+1:]) for i in range(4)]
        print("A03 omit T9/T10/T11/T12, contrast", j+1, *map(fmt, leave))
        assert sum(x > 0 for x in leave) == [2, 4, 4][j]


def calibration(path):
    with zipfile.ZipFile(path) as z:
        name, = [n for n in z.namelist() if n.replace(chr(92), "/") ==
                 "tables/paderborn_calibrated_policy_probe.csv"]
        rows = csv.DictReader(io.StringIO(z.read(name).decode("utf-8-sig")))
        rates = {}
        for r in rows:
            if r["BufferWindows"] != "24":
                continue
            key = r["HeldOutCondition"], int(r["Repeat"]), r["Method"]
            assert key not in rates and D(r["ActivationRate"]) == 1
            rates[key] = D(r["MissedFault"])
    conditions = sorted({c for c, _, _ in rates})
    methods = ["Source policy", "Calibrated confirmation policy"]
    assert len(conditions) == 4 and set(rates) == set(product(conditions, range(25), methods))
    means = []
    for c in conditions:
        a, b = [[100*rates[c, i, m] for i in range(25)] for m in methods]
        delta = [v-u for u, v in zip(a, b)]
        means.append(mean(delta))
        print(c, "pre/post/diff (%)", *map(fmt, (mean(a), mean(b), mean(delta))),
              "positive/tie/negative", *(sum((d > 0)-(d < 0) == s for d in delta) for s in (1, 0, -1)))
        if c.startswith("N15"):
            assert all(v == 0 for v in a)
    leave = [mean(means[:i]+means[i+1:]) for i in range(4)]
    print("G01 mean and omit one condition in order above", fmt(mean(means)), *map(fmt, leave))
    assert fmt(mean(means)) == "-6.97" and fmt(leave[0]) == "1.80"


def streams(paths):
    db = {}
    for i, path in enumerate(paths):
        block = {}
        for r in read(path):
            if tuple(r[k] for k in ("dataset", "backbone", "method", "train_norm", "hp", "batch_size")) != (
                    "FD", "CNN", "NO_ADAPT", "src", "default", "16"):
                continue
            if i and (r["stream"] != "test" or r["n_windows"] != "901"):
                continue
            if r["order"] not in ("iid", "dir0.1", "sorted") or r["rule"] not in ("none", "bn_batch", "tent"):
                continue
            key = r["order"], r["scenario"], int(r["seed"]), r["aug"], r["rule"]
            assert key not in block
            block[key] = D(r["f1"])
        assert len(block) == [540, 540, 360][i]
        if i == 1:
            assert db == block
        elif i == 2:
            assert not set(db).intersection(block)
        db.update(block)
    pairs = sorted({key[1] for key in db})
    assert len(pairs) == 10
    def gains(n, start=0):
        result = {}
        for o, p, rule in product(["iid", "dir0.1", "sorted"], pairs, ["bn_batch", "tent"]):
            result[o, p, rule] = tuple(mean(db[o,p,s,a,rule]-db[o,p,s,a,"none"]
                                           for s in range(start, n)) for a in ("none", "shift"))
        return result
    three, five = gains(3), gains(5)
    for threshold in (0, 1):
        def select(data):
            return {k: (x > 0, y > 0) for k, (x,y) in data.items()
                    if x*y < 0 and min(abs(x), abs(y)) > threshold}
        left, right = select(three), select(five)
        common = left.keys() & right.keys()
        print("C09 threshold", threshold, "3 / 5 / intersection / union / same orientation",
              len(left), len(right), len(common), len(left.keys() | right.keys()),
              sum(left[k] == right[k] for k in common))
        print("Common by order, direction and rule", [dict(Counter(k[i] for k in sorted(common))) for i in range(3)])
        late = select(gains(5, 3))
        held = late.keys() & left.keys()
        print("Seeds 3-4 alone / intersection with 0-2 / same orientation",
              len(late), len(held), sum(left[k] == late[k] for k in held))
        print("Shared with 3-4", sorted(held))
        assert (len(left), len(right), len(common)) == [(12, 12, 7), (8, 8, 4)][threshold]
        assert len(late) == len(held) == 4 and all(left[k] == late[k] for k in held)
        assert all(left[k] == right[k] for k in common)
        if threshold == 1:
            assert held == common == set(product(["sorted"], ["0to1", "0to3"], ["bn_batch", "tent"]))
    for n, data in [("0-2", three), ("0-4", five), ("3-4", gains(5, 3))]:
        for rule in ["bn_batch", "tent"]:
            print("Opposite mean gains by rule", n, rule,
                  sum(x*y < 0 for k, (x,y) in data.items() if k[2] == rule), "/ 30")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("inputs", nargs=4, type=Path, metavar="FILE", help="S1 ZIP, Part 6 CSV, Part 7 CSVs (0-2 then 3-4)")
    inputs = cli.parse_args().inputs
    for path, expected in zip(inputs, SHA):
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, path
    ledger()
    motor()
    calibration(inputs[0])
    streams(inputs[1:])
