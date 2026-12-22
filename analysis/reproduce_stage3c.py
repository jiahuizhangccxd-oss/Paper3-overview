"""Stage 3C. Run with Python 3.9+ and the original C09 tta.csv as sole argument.
The input URI and version are recorded in reproduce_stage2c.py. No training.
Print derived contrasts to stdout. Write the historical figure to the working directory with --figure.
Use reproduce_stage6e.py --fd for the current manuscript.
"""
import csv
import io
import sys
from decimal import Decimal as D
from itertools import product
from pathlib import Path
from statistics import mean, median
from reproduce_stage2c import load_cells, report, ORDERS, PAIRS, RULES, SEEDS, AUGS

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "tables"


def read(name):
    with (TABLES / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def audit():
    old, new = map(read, ("stage3b_screening.csv", "stage3c_x01b.csv"))
    assert len(old) == 107 and [int(r["rank"]) for r in new] == list(range(1, 41))
    assert len({r["ieee_id"] for r in new}) == len({r["doi"].lower() for r in new}) == 40
    for r in new:
        if r["prior_positions"]:
            assert any((o["key"], o["positions"], o["identifier"].lower()) ==
                       (r["key"], r["prior_positions"], r["doi"].lower()) for o in old)
        else:
            assert not any(r["doi"].lower() == o["identifier"].lower() for o in old)
    assert len({r["key"] for r in old+new}) == 121
    for o in old:
        if "X01." in o["positions"]:
            assert any(o["key"] == r["key"] and r["ieee_id"] in o["alt"] for r in new)
    print("X01b", len(new), "new", sum(not r["prior_positions"] for r in new))
    for method in ("Without Replay", "Proposed"):
        group = [r for r in read("stage2b_comparisons.csv")
                 if r["stage_id"] == "A16" and r["comparison"] == method]
        assert len({r["stratum"] for r in group}) == len(group) == 36
        for fault in ("DE", "SE", "VU", "ALL"):
            rows = [r for r in group if fault == "ALL" or r["stratum"].split("_")[1] == fault]
            ds = [D(r["comparison_pct"]) - D(r["reference_pct"]) for r in rows]
            assert ds == [D(r["delta_pp"]) for r in rows]
            print("A16", method, fault, len(ds), sum(x > 0 for x in ds), mean(ds), median(ds))


def contrasts(path):
    cells = load_cells(path)
    out = io.StringIO()
    report(cells, out)
    if out.getvalue() != (TABLES/"stage2c_fd.csv").read_text(encoding="utf-8"):
        raise ValueError("C09 contrasts differ from the archived version")
    data = []
    for order, rule, pair in product(ORDERS, RULES[1:], PAIRS):
        starts, ends, interactions = [], [], []
        for seed in SEEDS:
            a, b, c, d = (cells[order, pair, seed, aug, r]
                          for aug, r in product(AUGS, ("none", rule)))
            starts.append(c-a)
            ends.append(d-b)
            interactions.append((d-c)-(b-a))
        e, i = mean(ends), mean(interactions)
        same = sum(x*e > 0 and y*i > 0 for x, y in zip(ends, interactions))
        data.append((order, rule, pair, mean(starts), e, i, same))
    print("C09 checked", len(cells), "cells,", len(data), "direction comparisons")
    print("Opposite signs by order, rule and number with all seed signs reproduced")
    for o, r in product(ORDERS, RULES[1:]):
        sub = [x for x in data if x[:2] == (o, r) and x[4]*x[5] < 0]
        print(o, r, len(sub), sum(x[6] == 3 for x in sub))
    for t in map(D, ("0", "0.1", "0.5", "1", "2")):
        sub = [x for x in data if min(abs(x[4]), abs(x[5])) > t and x[4]*x[5] < 0]
        print("Both magnitudes >", t, "endpoint +/-", sum(x[4] > 0 for x in sub),
              sum(x[4] < 0 for x in sub), "all seeds agree", sum(x[6] == 3 for x in sub))
    return data


def figure():
    rows = [r for r in read("stage2c_fd.csv") if r["domain_pair"] == "Mean" and r["rule"] == "tent"]
    assert [r["order"] for r in rows] == list(ORDERS)
    navy, teal, orange = "#142f49", "#006e75", "#b84b20"
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="616" viewBox="0 0 1200 616">',
           '<title>单通道轴承基准中两种训练起点从冻结到 Tent 的变化</title>',
           '<rect width="1200" height="616" fill="white"/>',
           '<g font-family="Noto Sans CJK SC, Microsoft YaHei, sans-serif">']

    def label(x, y, s, color=navy, size=19, anchor="middle", bold=400):
        svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                   f'font-weight="{bold}" text-anchor="{anchor}">{s}</text>')

    def line(x, y, u, v, color, width=1, dash="none"):
        svg.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" '
                   f'stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash}"/>')

    def y(val):
        return 145+(100-float(val))*3.65

    label(28, 41, "目标流顺序与测试时适应收益", size=29, anchor="start", bold=700)
    label(30, 78, "Paderborn 单通道轴承  /  Macro-F1（0–100）", size=18, anchor="start")
    for j, (name, col) in enumerate([("常规训练", teal), ("随机偏移增强", orange)]):
        x = 788+j*179
        line(x, 49, x+46, 49, col, 4, "8 4" if j else "none")
        label(x+54, 56, name, col, 18, "start", 600)
    for v in range(20, 101, 20):
        label(64, y(v)+6, v, "#567081", 16, "end")
        line(77, y(v), 1166, y(v), "#dbe3e8")
    for k, (r, title) in enumerate(zip(rows, ("随机打乱", "Dirichlet α = 1", "Dirichlet α = 0.1", "按类别连续"))):
        mid = 213 + 272*k
        if k:
            line(mid-136, 98, mid-136, 552, "#dbe3e8")
        label(mid, 119, title, size=20, bold=600)
        for j, (prefix, col) in enumerate([("plain", teal), ("shift", orange)]):
            x1, x2 = mid-67, mid+67
            a, b = [y(r[prefix+"_"+step]) for step in ("frozen", "adapt")]
            line(x1, a, x2, b, col, 4, "8 4" if j else "none")
            for x, h in ((x1, a), (x2, b)):
                if j:
                    svg.append(f'<rect x="{x-5}" y="{h-5}" width="10" height="10" fill="{col}"/>')
                else:
                    svg.append(f'<circle cx="{x}" cy="{h}" r="5" fill="{col}"/>')
        label(mid-67, 467, "冻结", size=17)
        label(mid+67, 467, "Tent", size=17)
        label(mid, 505, "终点差   " + format(D(r["adapted_gap"]), "+.2f"), bold=600)
        label(mid, 536, "交互差   " + format(D(r["interaction"]), "+.2f"), bold=600)
    label(29, 590, "差值均按增强组减常规组计算。每个点为 10 个迁移方向、各 3 个种子的均值。数据来自 C09 公开结果。", size=18, anchor="start")
    svg.append("</g></svg>")
    target = Path("fig4_stage3c.svg")
    target.parent.mkdir(exist_ok=True)
    target.write_text("\n".join(svg)+"\n", encoding="utf-8")


if __name__ == "__main__":
    audit()
    contrasts(sys.argv[1])
    if "--figure" in sys.argv:
        figure()
