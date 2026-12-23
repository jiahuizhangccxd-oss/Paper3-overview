"""Stage 5B. Python 3.9+. Optional argument: Bian et al. Supplement S1 ZIP.

No author code is run. See analysis/stage5b.md for sources and assumptions.
"""
import csv
import io
import sys
import zipfile
from collections import Counter
from decimal import Decimal as D
from itertools import product
from statistics import mean

from reproduce_stage3c import read


def check(a, b):
    if a != b:
        raise ValueError(f"{a!r} != {b!r}")


def search():
    old, new = read("stage5a_ieee.csv"), read("stage5b_ieee.csv")
    fields = ("ieee_id", "year", "x02_rank", "x03_rank", "x01b_rank", "url")
    def ids(rows):
        return [tuple(r[f] for f in fields) for r in rows]
    check(ids(new), ids(old))
    check(len(set(r["ieee_id"] for r in new)), 308)
    check(sum(not o["title"] and bool(n["title"]) for o,n in zip(old,new) if int(o["year"])>=2020), 243)
    check(sum(all(r[k] for k in ("authors","venue","title")) for r in new), 308)
    check(Counter(r["queue"] for r in new), dict(T=227,Q=16,P=37,A=12,B=7,Y=9))
    check(len(set(r["doi"].lower() for r in new if r["doi"])), 67)
    check(sum(bool(r["doi"] and r["x03_rank"]) for r in new), 19)
    ar = read("stage5b_arxiv.csv")
    check(len(set(r["arxiv_id"] for r in ar)), 43)
    check(Counter(q for r in ar for q in r["queries"].split("|")), dict(zip("1234",[12,18,18,8])))
    print("IEEE ranks matched, 308 titles. arXiv: 43 identifiers.")


# G01. Differences in points, ordered by the four conditions below.
# First 16 rows: ordered full stage, F1 and accuracy. Last 12: random
# probe means of F1 and miss-rate differences, counts of increased misses
# and simultaneous F1/miss-rate increases, out of 25 per cell.
CONDITIONS = "N09_M07_F10 N15_M01_F10 N15_M07_F04 N15_M07_F10".split()
DATA = """
24 N09_M07_F10 26.52100 19.95600
24 N15_M01_F10 -0.43900 -0.43900
24 N15_M07_F04 -0.21900 -0.21900
24 N15_M07_F10 -3.69900 -3.72800
48 N09_M07_F10 26.45700 19.90700
48 N15_M01_F10 -1.38700 -1.38900
48 N15_M07_F04 -1.38900 -1.38900
48 N15_M07_F10 -2.08500 -2.08400
96 N09_M07_F10 22.83200 16.40600
96 N15_M01_F10 -1.04200 -1.04200
96 N15_M07_F04 -0.78100 -0.78100
96 N15_M07_F10 -0.78100 -0.78100
192 N09_M07_F10 24.62700 17.70800
192 N15_M01_F10 -1.04200 -1.04200
192 N15_M07_F04 -0.69500 -0.69400
192 N15_M07_F10 -1.04200 -1.04200
24 N09_M07_F10 22.4814800 -33.28100 0 0
24 N15_M01_F10 -3.7735200 2.0602800 22 0
24 N15_M07_F04 -2.4514800 0.9243200 17 0
24 N15_M07_F10 -2.3855200 2.4005600 22 0
48 N09_M07_F10 23.4979600 -33.5181600 0 0
48 N15_M01_F10 -2.9689600 1.1407200 20 0
48 N15_M07_F04 -1.9307200 0.5143600 12 0
48 N15_M07_F10 -1.4257200 1.2805600 22 0
96 N09_M07_F10 26.217800 -35.4392400 0 0
96 N15_M01_F10 -1.7339600 0.7317600 19 0
96 N15_M07_F04 -1.2848400 0.5249200 13 0
96 N15_M07_F10 -1.3774400 1.5030400 24 0
"""


def archive(path, ordered):
    stem = "ordered_calibration_fold_results" if ordered else "calibrated_policy_probe"
    fname = "tables/paderborn_" + stem + ".csv"
    with zipfile.ZipFile(path) as z:
        name, = [n for n in z.namelist() if n.replace(chr(92), "/") == fname]
        with z.open(name) as raw:
            rows = list(csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")))
    check(len(rows), 64 if ordered else 600)
    methods = (["Source-only full stage", "Ordered-buffer normalized full stage"] if ordered
               else ["Source policy", "Calibrated confirmation policy"])
    grid = {}
    for r in rows:
        if r["Method"] not in methods:
            continue
        n = int(r["BufferWindows"])
        k = n, r["HeldOutCondition"], int(r.get("Repeat", 0)), r["Method"]
        check(k in grid, False)
        grid[k] = r
        if ordered:
            check(int(r["ScoredWindows"]), 480-n)
        else:
            check(D(r["ActivationRate"]), 1)
    reps = range(1 if ordered else 25)
    sizes = [24,48,96,192] if ordered else [24,48,96]
    check(set(grid), set(product(sizes, CONDITIONS, reps, methods)))
    result = []
    for n,c in product(sizes, CONDITIONS):
        diff = []
        for i in reps:
            a,b = (grid[n,c,i,m] for m in methods)
            diff.append(tuple(100*(D(b[k])-D(a[k])) for k in
                              ("MacroF1", "Accuracy" if ordered else "MissedFault")))
        item = [str(n), c, *map(mean, zip(*diff))]
        if not ordered:
            item += [sum(y>0 for x,y in diff), sum(y>0 and x>0 for x,y in diff)]
        result.append(item)
    return result


def calibration(path):
    data = [[n,c,*map(D,vals)] for n,c,*vals in
            (line.split() for line in DATA.strip().splitlines())]
    if path:
        check(archive(path, True) + archive(path, False), data)
        print("G01 supplementary ZIP: 16 ordered pairs and 300 random pairs verified")
    for label, rows in [("ordered",data[:16]),("random",data[16:])]:
        for n in sorted({int(r[0]) for r in rows}):
            group = [r for r in rows if int(r[0])==n]
            check([r[1] for r in group], CONDITIONS)
            check([r[2]>0 for r in group], [True,False,False,False])
            stats = [mean(v) if j<2 else sum(v) for j,v in enumerate(zip(*(r[2:] for r in group)))]
            if label == "random":
                check(stats[2:], [{24:61,48:54,96:56}[n],0])
            print(label, n, *stats)


# A18 Table IV, author version. Units 0.001. Exclude Tri-Training and full CGSA.
# C1, C2, C3 and published average for each injected fault, then total average.
MOTOR = [
    [760,846,760,817,850,850,788],
    [371,449,372,475,457,454,419],
    [1000,1000,1000,1000,1000,1000,1000],
    [710,765,711,764,769,768,736],
    [760,846,760,818,850,850,788],
    [843,938,843,952,947,944,894],
    [1000,1000,1000,1000,1000,1000,1000],
    [867,928,868,923,932,932,894],
    [760,846,760,819,850,850,788],
    [793,531,791,578,528,525,769],
    [1000,999,1000,998,998,999,1000],
    [851,792,850,798,792,791,852],
    [810,828,810,829,831,830,827],
]


def motor():
    methods = "Tent-Full AdaContrast CoTTA DPLOT SURGEON OAFD".split()
    outcomes = []
    for j, method in enumerate(methods, 1):
        changes = [(MOTOR[i][j]-MOTOR[i][0]) for i in [3,7,11,12]]
        outcomes.append(changes[-1]>0 and changes[2]<0)
        print(method, "VU, SE, ball, total (pp):", *(D(v)/10 for v in changes))
    check(sum(outcomes),4)
    check(MOTOR[9][1]-MOTOR[9][0],-262)


# A16 Table I Baseline (0.001), in table order. The missing T0 is never imputed.
MLP = [788,772,808,818,800,760,812,756,847,845,869,887,752,739,764,773,927,957,926,990,954,948,959,990,646,608,649,564,921,864,949,955,999,998,1000,984]


def bounds():
    strata = ["%s%%_%s_%sNm" % x for x in product((30,50,70),("DE","SE","VU"),(20,30,15,40))]
    check(len(MLP),len(strata))
    for method in ("Without Replay","Proposed"):
        rows = [r for r in read("stage2b_comparisons.csv") if r["stage_id"]=="A16" and r["comparison"]==method]
        grid = {r["stratum"]:r for r in rows}
        check(len(rows),36)
        check(set(grid),set(strata))
        positive = {}
        for s,base in zip(strata,MLP):
            r = grid[s]
            check(r["reference"],"Frozen DANN")
            delta = D(r["comparison_pct"])-D(r["reference_pct"])
            check(delta,D(r["delta_pp"]))
            lower = D(base)/10 + delta - 100
            if lower>0:
                positive[s] = lower
                check(lower>D("0.15"), True)
            else:
                check(lower+100>0,True)
        check(list(positive),["50%_SE_30Nm","50%_VU_30Nm","70%_VU_20Nm","70%_VU_30Nm","70%_VU_15Nm"])
        print(method, "lower bounds (pp)", *positive.items())


if __name__ == "__main__":
    search()
    calibration(sys.argv[1] if len(sys.argv)>1 else None)
    motor()
    bounds()
