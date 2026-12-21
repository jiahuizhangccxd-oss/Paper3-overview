"""Recalculate and check Tables 5a–c from the two archived CSVs (Python 3.9+).
Optional argument: original Part 6 tta.csv to verify the archive at seed level.
"""
import csv
import io
import sys
from decimal import Decimal as D, ROUND_HALF_UP
from statistics import mean, median
from reproduce_stage2c import ORDERS, PAIRS, load_cells, report
from reproduce_stage3c import ROOT, TABLES, read


def points(x):
    return format(x.quantize(D("0.01"), rounding=ROUND_HALF_UP), "+.2f").replace("-", "−")


def check(section, expected):
    text = (ROOT / "paper/draft/main.md").read_text(encoding="utf-8")
    block = text.split("**表 " + section + "　", 1)[1].split("\n\n")[1]
    rows = [[x.strip() for x in row.split("|")[1:-1]] for row in block.splitlines()[2:]]
    if section == "5a":
        rows = [row[:-1] for row in rows]  # last column describes unavailable class recalls
    if rows != expected:
        raise ValueError(f"{section} differs from manuscript\n{rows}\n{expected}")
    for row in rows:
        print(section, *row)


def replay():
    data = [r for r in read("stage2b_comparisons.csv") if r["stage_id"] == "A16"]
    rows = []
    for fault, label in [("DE", "动态偏心"), ("SE", "静态偏心"),
                         ("VU", "电压不平衡"), ("ALL", "全部场景")]:
        row = [label]
        by_scene = {}
        for method in ("Without Replay", "Proposed"):
            vals = [r for r in data if r["comparison"] == method
                    and (fault == "ALL" or r["stratum"].split("_")[1] == fault)]
            base = {r["stratum"]: D(r["reference_pct"]) for r in vals}
            if len(base) != len(vals) or len(vals) != (36 if fault == "ALL" else 12):
                raise ValueError("Duplicate or missing scene")
            if by_scene and base != by_scene:
                raise ValueError("Different frozen baseline")
            by_scene = base
            delta = [D(r["comparison_pct"]) - base[r["stratum"]] for r in vals]
            row.extend([points(mean(delta)), f"{sum(x > 0 for x in delta)}/{len(delta)}"])
            if fault == "ALL":
                print(method, "median", points(median(delta)))
        rows.append(row)
    check("5a", rows)


def streams():
    data = [r for r in read("stage2c_fd.csv") if r["domain_pair"] != "Mean"]
    scores = {(r["order"], r["domain_pair"], r["rule"]): r for r in data}
    keys = {(o, p, r) for o in ORDERS for p in PAIRS for r in ("tent", "bn_batch")}
    if set(scores) != keys or len(scores) != len(data) or any(r["n_pair_seed"] != "3" for r in data):
        raise ValueError("Incomplete stream grid")
    labels = ["随机打乱", r"Dirichlet $\alpha=1$", r"Dirichlet $\alpha=0.1$", "按类连续"]
    b, c = [], []
    for o, label in zip(ORDERS, labels):
        values = []
        for p in PAIRS:
            bn, tent = (scores[o, p, rule] for rule in ("bn_batch", "tent"))
            if any(bn[k] != tent[k] for k in ("plain_frozen", "shift_frozen")):
                raise ValueError("Unmatched training starts")
            b0, b1, t0, t1 = (D(r[k]) for r in (bn, tent) for k in ("plain_gain", "shift_gain"))
            values.append((b0, t0, t0-b0, t1, b1-b0, (t1-b1)-(t0-b0), t1-t0))
        cols = list(zip(*values))
        avg = [points(mean(col)) for col in cols]
        b.append([label, *avg[:3], *(f"{sum(x > 0 for x in col)}/10" for col in cols[1:3])])
        c.append([label, avg[1], *avg[3:]])
    check("5b", b)
    check("5c", c)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        out = io.StringIO()
        report(load_cells(sys.argv[1]), out)
        if out.getvalue() != (TABLES / "stage2c_fd.csv").read_text(encoding="utf-8"):
            raise ValueError("Archive differs from supplied stream results")
        print("720 seed-level results verified against archived contrasts")
    replay()
    streams()
