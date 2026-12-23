"""Audit manuscript anchors and within-protocol contrasts. Python 3.9+.
Use --s1 for the original supplement (NumPy required) and --part7 for the
two published CSVs. No network access, fitting or execution of author code.
"""
import argparse
import csv
import hashlib
import io
import re
import zipfile
from collections import defaultdict
from decimal import Decimal as D, ROUND_HALF_UP
from itertools import product
from statistics import mean

from reproduce_stage3c import ROOT, read
from reproduce_stage5b import MOTOR, MLP, CONDITIONS, check
from reproduce_stage6b import PAIRS, RULES, TWO, load

DRAFT = (ROOT / "paper/draft/main.md").read_text(encoding="utf-8")
DATA = read("stage2b_comparisons.csv")


def rounded(x, n=2):
    return x.quantize(D(1).scaleb(-n), rounding=ROUND_HALF_UP)


def links():
    index = (ROOT / "analysis/stage6d.md").read_text(encoding="utf-8")
    anchors = set(re.findall(r"stage6d.md#([a-z0-9-]+)", DRAFT))
    required = set("a02 a03 a07 c04 d01 a16 a18-motor a18-gear g01 c09 timing other".split())
    check(anchors, required)
    for slug in anchors:
        check(len(re.findall(r"^### "+slug+"$", index, re.M | re.I)), 1)
    cited = set(re.findall(r"@([A-Za-z0-9_:-]+)", DRAFT))
    keys = {r["study_id"] for r in read("literature_matrix.csv")} & cited
    check({k for k in keys if k not in index}, set())
    check(len(keys), 37)
    check(DRAFT.index("### 7.1") < DRAFT.index("**表 5c") < DRAFT.index("**表 6a"), True)
    for phrase in ["31.29 至 81.00", "30.14", "6.98", "30\\,401", "5.12%", "12.6",
                   "−25.92", "−11.38", "0.15", "10.73", "−38.14", "61/100"]:
        check(phrase in DRAFT, True)
    print("Index anchors", len(anchors), "non-review keys", len(keys))


def contrasts():
    for start, end, key in [(2,61,"A02"), (62,131,"A03"), (132,140,"A07"),
                            (153,224,"A16"), (241,250,"A18"), (251,260,"A45"),
                            (261,280,"A46")]:
        check({r["stage_id"] for r in DATA[start-2:end-1]}, {key})
    pairs = []
    for t in range(1, 10):
        values = {r["comparison"]: D(r["comparison_pct"]) for r in DATA
                  if r["stage_id"]=="A02" and r["stratum"]==f"T{t}"}
        pairs.append((values["Current"]-values["Acoustic"],
                      values["Mask acoustic"]-values["Mask current"]))
    check(pairs[2], (D("-38.14"), D("10.73")))
    check(pairs[-1], pairs[-2])
    check(sum(x<0<y for x,y in pairs[:-1]), 8)
    t12 = {r["comparison"]: D(r["comparison_pct"]) for r in DATA
           if r["protocol_id"]=="A03-motor" and r["stratum"]=="T12"}
    ref = D(DATA[124-2]["reference_pct"])
    check((t12["M4"]-ref, t12["MUGTN"]-t12["M4"], t12["MUGTN"]-ref),
          (D("-9"), D("18.81"), D("9.81")))
    check(D(DATA[139-2]["comparison_pct"]), D("75.36"))
    check([row[1]-row[0] for row in (MOTOR[9], MOTOR[11], MOTOR[12])], [-262,-59,18])
    check([D(DATA[n-2]["delta_pp"]) for n in (241,249)], [D("-8.90"), D("5")])
    print("A02 all tasks", pairs, "A03", ref, t12["M4"], t12["MUGTN"])


def recall(a, p):
    return max(D(0), (a-p)/(1-p)), min(D(1), a/(1-p))


def bounds():
    rows = {(r["stratum"],r["comparison"]): r for r in DATA if r["stage_id"]=="A16"}
    check(len(rows), 72)
    s = "30%_DE_40Nm"
    row = rows[s, "Without Replay"]
    a, b = (D(row[k])/100 for k in ("reference_pct", "comparison_pct"))
    check((a,b), (D(".952"),D(".433")))
    check(D(rows[s, "Proposed"]["comparison_pct"]), D(100))
    lf, uf = recall(a, D(".30"))
    lu, uu = recall(b, D(".30"))
    safe = (a-b-D(".001")-D(".31"))/D(".69")
    check([rounded(x*100) for x in (lf-uu, uf-lu, safe)], list(map(D, ("31.29","81","30.14"))))
    print("A16 conditional recall drop (pp)", 100*(lf-uu), 100*(uf-lu), 100*safe)
    keys = ["%s%%_%s_%sNm" % x for x in product((30,50,70), ("DE","SE","VU"), (20,30,15,40))]
    check(len(keys), len(MLP))
    for method, minimum, example in (("Without Replay","-25.92","12.3"), ("Proposed","-11.38","12.6")):
        lower = {}
        for k, baseline in zip(keys, MLP):
            row = rows[k,method]
            gain = D(row["comparison_pct"])-D(row["reference_pct"])
            lower[k] = gain + D(baseline)/10 - 100
        check(lower["70%_VU_30Nm"], D(example))
        check(rounded(mean(lower.values())), D(minimum))
        check(sum(v>D(".15") for v in lower.values()), 5)
        check(sum(v>0 for v in lower.values()), 5)
        print(method, "mean interval (pp)", mean(lower.values()), mean(lower.values())+100)


def pooled(path):
    import numpy as np
    check(hashlib.sha256(path.read_bytes()).hexdigest(),
          "d8848aaa265e119ab1e5f2e8acc18ca408694d7a46707835556ecc995e62fb24")
    with zipfile.ZipFile(path) as z:
        name, = [n for n in z.namelist() if n.replace(chr(92), "/") ==
                 "tables/paderborn_calibrated_policy_probe.csv"]
        rows = list(csv.DictReader(io.StringIO(z.read(name).decode("utf-8-sig"))))
    rates = {}
    for row in rows:
        if row["BufferWindows"] != "24":
            continue
        key = row["HeldOutCondition"], int(row["Repeat"]), row["Method"]
        check(key in rates, False)
        rates[key] = D(row["MissedFault"])
    check(len(rates), 200)
    methods = ("Source policy", "Calibrated confirmation policy")
    totals = defaultdict(lambda: [0,0,0])
    paired = []
    for fold, condition in enumerate(CONDITIONS):
        for rep in range(25):
            rng = np.random.default_rng(20260609+fold*1000+240+rep)
            scored = rng.permutation(480)[24:]
            n = int((scored >= 160).sum())
            rr = [rates[condition, rep, method] for method in methods]
            counts = []
            for rate in rr:
                # Five decimal places. At most one feasible integer count.
                count, = [k for k in range(n+1) if abs(D(k)/n-rate) <= D(".000005")]
                counts.append(count)
            paired.append(100*(rr[1]-rr[0]))
            for j, value in enumerate([n]+counts):
                totals[condition][j] += value
    n, old, new = map(sum, zip(*totals.values()))
    check((n, old, new), (30401,3252,1129))
    check(sum(v>0 for v in paired), 61)
    check(rounded(mean(paired)), D("-6.97"))
    check(rounded(D(100)*(new-old)/n), D("-6.98"))
    print("G01 reconstructed fault windows and missed counts", dict(totals))


def part7(files):
    early, late = [load(path,i) for i,path in enumerate(files,1)]
    db = {**early, **late}
    for order, expected in zip(TWO, (["70.3","91.8","92.2"], ["70.3","33.7","33.4"])):
        values = [mean(db[16,order,p,s,"none",rule] for p,s in product(PAIRS,range(5)))
                  for rule in RULES]
        check([rounded(x,1) for x in values], list(map(D, expected)))
        print("C09 Table 38 FD", order, values)


if __name__ == "__main__":
    from pathlib import Path
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--s1", type=Path)
    cli.add_argument("--part7", nargs=2)
    args = cli.parse_args()
    links()
    contrasts()
    bounds()
    if args.s1:
        pooled(args.s1)
    if args.part7:
        part7(args.part7)
    print("S1 checked", bool(args.s1), "Part 7 checked", bool(args.part7))
