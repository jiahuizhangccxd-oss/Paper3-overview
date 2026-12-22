"""Check Stage 6A review coverage and two sensitivity tables. Python 3.9+.

Optional S1 ZIP and Part 6 CSV inputs are documented in stage5c.md.
All comparisons are descriptive. No model fitting or network calls.
"""
import argparse
import re
from decimal import Decimal as D, ROUND_HALF_UP
from statistics import mean

from reproduce_stage2c import ORDERS, contrast, load_cells
from reproduce_stage3c import ROOT, read
from reproduce_stage5b import DATA, CONDITIONS, archive, check

DRAFT = (ROOT / "paper/draft/main.md").read_text(encoding="utf-8")
REVIEW = (ROOT / "literature/review_comparison.md").read_text(
    encoding="utf-8").split("## Stage 3A", 1)[0]


def coverage():
    bib = (ROOT / "references/references.bib").read_text(encoding="utf-8")
    keys = re.findall(r"^@\w+\{([^,]+),", bib, re.M)
    check(len(keys), len(set(keys)))
    matrix = {r["study_id"] for r in read("literature_matrix.csv")}
    rows = [l for l in REVIEW.splitlines() if l.startswith("| [")]
    cited = set(re.findall(r"@([A-Za-z0-9_:-]+)", DRAFT))
    ids = [l.split("](", 1)[0][3:] for l in rows]
    check((len(ids), len(set(ids))), (18, 18))
    check(sum("· 正文" in l for l in rows), 10)
    check(sum("摘要" in l for l in rows), 8)
    check(set(ids) & matrix, set())
    check(set(ids) - cited, set())
    check(cited - set(keys), set())
    check(re.findall(r"^## (\d+) ", DRAFT, re.M), list("12345678"))
    print("Reviews, manuscript citations:", len(ids), len(cited))


def rows_after(header):
    block = REVIEW.split(header, 1)[1].split("\n\n", 1)[0]
    return [[v.strip() for v in l.split("|")[1:-1]] for l in block.splitlines()[2:]]


def fmt(x, digits):
    rounded = x.quantize(D(1).scaleb(-digits), rounding=ROUND_HALF_UP)
    return format(rounded, "+f").replace("-", "−")


def calibration(path):
    values = {}
    for line in DATA.strip().splitlines()[16:]:
        n, condition, _, delta, *_ = line.split()
        values[n, condition] = D(delta)
    check(len(values), 12)
    if path:
        records = archive(path, False)
        check({(n,c): delta for n,c,_,delta,*_ in records}, values)
    rows = []
    for n in ("24", "48", "96"):
        effects = [values[n,c] for c in CONDITIONS]
        a, b = effects[0], mean(effects[1:])
        check(a < 0 < min(effects[1:]), True)
        w = b/(b-a)
        check(abs(w*a + (1-w)*b) < D("1e-20"), True)
        rows.append([n, fmt(a,3), fmt(b,3), fmt(mean(effects),3), fmt(b,3),
                     fmt(100*w,2)[1:]+"%"])
    check(rows, rows_after("| 校准窗 | a | b |"))
    print("G01", rows)


def stream(path):
    raw = load_cells(path) if path else None
    data = read("stage2c_fd.csv")
    rows = []
    for order in ORDERS:
        row, = [r for r in data if (r["domain_pair"], r["rule"], r["order"])
                == ("3to2", "tent", order)]
        base = tuple(D(row[k]) for k in ("plain_gain", "shift_gain", "interaction", "adapted_gap"))
        vals = contrast(raw,order,"tent",["3to2"])[4:] if raw else base
        check([fmt(v,4) for v in vals], [fmt(v,4) for v in base])
        x,y,i,g = vals
        check(i < 0 < g, True)
        rows.append([fmt(v,2) for v in (x,y,g,i)])
    table = rows_after("| 顺序 | 常规增益 | 增强增益 |")
    check([r[1:] for r in table], rows)
    print("C09", rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--s1", help="G01 S1 ZIP")
    parser.add_argument("--fd", help="C09 tta.csv")
    args = parser.parse_args()
    coverage()
    calibration(args.s1)
    stream(args.fd)
    print("Upstream files checked:", args.s1, args.fd)
