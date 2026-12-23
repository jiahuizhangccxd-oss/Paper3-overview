"""Rebuild the Stage 6C audit ledger from the dated source tables (Python 3.9+).
By default compare with the archived CSV. Use --write to regenerate it.
"""
import argparse
import csv
import io
import re
from collections import Counter, defaultdict
from itertools import combinations, product
from statistics import mean

from reproduce_stage3c import ROOT, TABLES, read
from reproduce_stage5b import check
from reproduce_stage6b import load, THREE, TWO, ORDERS, PAIRS, AUGS, RULES, D

DRAFT = (ROOT / "paper/draft/main.md").read_text(encoding="utf-8")
# These judgments are manual. No inference from a missing keyword to missing data.
NOTES = {
    "IEEE11009887": "摘要说明多目标域对抗训练，待核目标预访问和冻结对照",
    "IEEE10477388": "摘要提出类别分布对齐，待核不同设置下的训练权限与推理通道",
    "IEEE9941970": "摘要中跨域轴承振动的多尺度对齐，不能当作多物理输入",
    "IEEE11408109": "摘要含轴承和泵的成分匹配，待分任务核对传感器及更新时点",
    "IEEE10981655": "摘要定位于电梯工况评估，待核类别定义、目标访问和同流评分",
    "IEEE10025983": "摘要以无故障测量作仿真到实物映射，换相角误差预测与混合故障分类分列",
    "Wu2025Online": "A19 摘要。预训练增强、权重平均与记忆库有描述，待核同一更新器配两种训练起点及逐类损益",
    "Guo2025STraTA": "E03 摘要。时频特征与轻量更新可定位，待核实测物理输入、评分先后及同流冻结对照",
    "IEEE10664604": "摘要见事件相机与接触测振，待查推理时是否同时输入及工况划分",
    "IEEE11618913": "摘要确认跨域声学，未据此确认同步第二物理量",
    "IEEE11221242": "摘要的两路为声谱中谐波与打击成分，不能据此计作双传感器",
    "IEEE10749208": "摘要将声音可视化后分类，图像源自声音",
    "IEEE11233248": "摘要描述振动实时检测与显示，不能由实时显示推断无标签更新",
    "IEEE10243035": "摘要描述无源模型的目标聚类，待查流式评分时点与输入通道",
    "IEEE10058437": "摘要描述无源迁移，待查是否预取整个目标集及同流冻结对照",
    "arXiv2503.08749": "摘要按伪标签可靠性分组，待查适应与评分时序",
    "arXiv2502.00545": "摘要聚焦频域增强与重构，待查实际输入和独立分支",
    "arXiv2502.17524": "第7页目标微调，标签使用待核。与2508.07536同作者不同编号，独立性未定",
    "arXiv2508.07536": "§3.6.1 目标微调。与2502.17524独立性未定，均不用作在线证据",
    "IEEE11430185": "AeroGPT 同题名同作者。音频预训练不能确定推理传感器及在线更新",
}
EXCLUDE = {
    "IEEE11631678": "变流器开路", "IEEE11542132": "物联网漏洞检测",
    "IEEE10529501": "剩余寿命预测", "IEEE11073476": "光伏电池故障",
}
EXTRA = {"Wu2025Online": "A19", "Guo2025STraTA": "E03"}
EARLY = {"Ren2026UCF", "Wang2026MTMAG", "Li2026AGTN", "Ali2026Hypergraph", "Sowmya2025Sound"}
TARGET = {"Li2026GMP": "4A", "Bian2026Acquisition": "5A"}


def norm(title):
    return re.sub("[^a-z0-9]", "", title.lower())


def build():
    b, c, i, a, m, r, t = [read(f + ".csv") for f in (
        "stage3b_screening", "stage3c_x01b", "stage5b_ieee", "stage5b_arxiv",
        "literature_matrix", "stage5c_review", "stage3b2_review")]
    old = {x["key"]: x for x in b}
    for x in c:
        old.setdefault(x["key"], x)
    check((len(b), len(c), len(old)), (107, 40, 121))
    ieee = {x["key"] or "IEEE"+x["ieee_id"]: x for x in i if int(x["year"]) >= 2020}
    pre = {(x["prior_hint"] or ("IEEE11430185" if x["arxiv_id"] == "2506.16225"
                                else "arXiv"+x["arxiv_id"])): x
           for x in a if int(x["arxiv_id"][:2]) >= 20}
    check((len(i), len(a), len(ieee), len(pre)), (308, 43, 299, 38))
    check({q["ieee_id"] for q in c}, {x["ieee_id"] for x in ieee.values() if x["x01b_rank"]})
    keys = set(old) | set(ieee)
    check((len(set(old) & set(ieee)), len(keys & set(pre))), (45, 15))
    check((keys | set(pre)) & set(TARGET), set())
    keys |= set(pre) | set(TARGET)
    check(len(keys), 400)
    check(set(NOTES) | set(EXCLUDE) <= keys, True)
    mat, core = defaultdict(list), defaultdict(list)
    for x in m:
        mat[x["study_id"]].append(x)
    for x in r:
        core[x["study_id"]].append(x)
    check((len(core), len(r), len(mat)), (29, 32, 77))
    check((set(mat) | set(core)) - keys, set())
    check({k for k,v in ieee.items() if v["queue"] == "A"} - set(core), set(EXTRA))
    prev = {x["key"]: x for x in t}
    citations = defaultdict(set)
    section = "首页"
    for line in DRAFT.splitlines():
        if line.startswith("##"):
            section = line.split()[1]
        for key in re.findall(r"@([A-Za-z0-9_:-]+)", line):
            citations[key].add(section)
    reviews = set(re.findall(r"^\| \[([A-Za-z0-9_-]+)\]\(", (ROOT / "literature/review_comparison.md")
                             .read_text(encoding="utf-8").split("## Stage 3A")[0], re.M))
    check((len(reviews), len(citations), len(set(mat) & set(citations))), (18, 55, 37))
    check(set(citations)-keys, reviews)
    rows, titles, dois = [], {}, {}
    for k in sorted(keys):
        h, j, p, u = old.get(k, {}), ieee.get(k, {}), pre.get(k, {}), prev.get(k, {})
        refs, mm = core.get(k, []), mat.get(k, [])
        source = [x for x in (h, j, p) if x] or mm[:1]
        title = source[0]["title"]
        for x in source:
            check(norm(x["title"]), norm(title))
            check(titles.setdefault(norm(title), k), k)
            for field in ("doi", "identifier", "doi_or_url"):
                doi = x.get(field, "").lower().removeprefix("https://doi.org/")
                if doi.startswith("10."):
                    check(dois.setdefault(doi, k), k)
        unit = "|".join(x["unit"] for x in refs) or EXTRA.get(k, "")
        where = "|".join(x["locator"] for x in refs) or u.get("location") or (
            "|".join(dict.fromkeys(x["evidence_location"] for x in mm)) or "")
        basis = h.get("basis") or h.get("verification") or j.get("review") or "题名"
        why = h.get("reason") or j.get("note") or p.get("note") or ""
        if refs:
            access = refs[0]["access"]
            role = {"全文": "实验核查", "前轮全文记录": "实验核查", "代码": "实现核查",
                    "摘要或预览": "重点待核"}[access]
            basis = access
            why = " / ".join(x["unit"]+" "+x["interpretation"] for x in refs)
        elif k in EXTRA:
            role, basis = "重点待核", "摘要"
        elif k in EARLY:
            role, basis = "前轮机械参照", "前轮表图"
            why = mm[0]["limitations"]
        elif k in citations:
            role, basis = "方法参照", mm[0]["evidence_location"]
            why = mm[0]["screening_note"] or mm[0]["limitations"]
        elif h.get("decision") == "R" or re.search(r"\b(survey|review)\b", title, re.I):
            role, why = "综述线索", "独立于原始实验，供追引"
            if k == "IEEE10965929":
                why, basis = "同 Chen2025DG，综述层只计一次", "题名、作者、刊源"
        elif k in EXCLUDE:
            role, why = "任务不符", EXCLUDE[k]+"，不作机械类别诊断证据"
        elif k in NOTES:
            role = "边界参照" if k in {"IEEE11221242", "IEEE10749208", "IEEE11233248",
                                   "IEEE9941970", "IEEE10025983",
                                   "arXiv2508.07536", "arXiv2502.17524"} else "协议待核"
            basis = "摘要" if not k.startswith(("arXiv2502.17", "arXiv2508.")) else "前轮正文位置"
        elif u:
            role = "协议待核" if u["disposition"] == "待核" else "边界参照"
            basis, why = u["access"], u["open_issue"] or u["usable_evidence"]
        elif h:
            role = "协议待核" if h["decision"] in ("F", "U") else "边界参照"
        elif j.get("queue") == "B":
            role = "边界参照"
        else:
            role = "题录留存"
            why = "仅据题录无法确认物理输入、同流更新或匹配消融，未取作数值证据"
        if k == "Simhaa2026Hidden":
            where += "，另核 Part 7 两组种子"
        why = NOTES.get(k, why)
        if k == "IEEE11755929":
            why = j["note"]+"，不作无标签部署证据"
        check(bool(why and basis), True)
        rows.append(dict(study_id=k, early_key=h.get("key", ""), ieee_id=j.get("ieee_id", ""),
                         arxiv_id=p.get("arxiv_id", ""), directed=TARGET.get(k, ""),
                         queue=j.get("queue", ""), disposition=role, basis=basis, units=unit,
                         locator=where, rationale=why, cited_sections="|".join(sorted(citations.get(k, []))),
                         review_link="Chen2025DG" if k=="IEEE10965929" else "", title=title))
    counts = Counter(x["disposition"] for x in rows)
    check(counts, Counter({"实验核查":18, "实现核查":3, "重点待核":10, "方法参照":9,
                           "前轮机械参照":5, "综述线索":13, "任务不符":4, "边界参照":73,
                           "协议待核":26, "题录留存":239}))
    check(sum(bool(x["units"]) for x in rows), 31)
    check(len([x for x in rows if x["queue"]=="Q" and x["basis"]=="摘要"]), 13)
    print(counts)
    print("Cited", Counter(x["disposition"] for x in rows if x["cited_sections"]))
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def audit(paths):
    p6, early, late = [load(path, j) for j, path in enumerate(paths)]
    check({k: p6[k] for k in early}, early)
    check(len(early), 900)
    db = {**early, **late}
    check(len(db), 1500)

    def compare(data, batch, orders, seeds):
        opposite, unanimous, rank, margin = set(), set(), set(), set()
        for key in product(orders, PAIRS, RULES[1:]):
            order, direction, rule = key
            rows = []
            for seed in seeds:
                f0, t0, f1, t1 = (data[batch, order, direction, seed, a, r]
                                  for a, r in product(AUGS, ("none", rule)))
                rows.append((t0-f0, t1-f1, t1-t0))
            x, y, z = map(mean, zip(*rows))
            if key == ("iid", "3to2", "tent"):
                gap = z
            if x*y < 0:
                opposite.add(key)
                if min(abs(x), abs(y)) > 1:
                    margin.add(key)
                if all(u*x > 0 and v*y > 0 for u, v, _ in rows):
                    unanimous.add(key)
            if z*(y-x) < 0:
                rank.add(key)
        return opposite, (len(opposite), len(unanimous), len(margin), len(rank)), gap

    plan = [(p6, 16, ORDERS, 3), (db, 16, THREE, 3), (db, 16, THREE, 5),
            (db, 16, TWO, 5), (db, 64, TWO, 5)]
    results = [compare(d, b, o, range(n)) for d, b, o, n in plan]
    check([x[1] for x in results], [(14,4,10,18), (12,2,8,12), (12,0,8,14),
                                    (6,0,4,9), (9,2,4,6)])
    check([x[2] for x in results[1:3]], [D("0.091"), D("-0.343")])
    for a, b, overlap in ((1, 2, 7), (3, 4, 4)):
        check(len(results[a][0] & results[b][0]), overlap)
        print("Overlap", sorted(results[a][0] & results[b][0]))
    for (_, batch, orders, n), (_, (f, u, margin, rank), gap) in zip(plan, results):
        total = len(orders)*len(PAIRS)*len(RULES[1:])
        expected = f"| {len(orders)} | {batch} | {n} | {f}/{total} | {u}/{f} | {margin}/{total} | {rank}/{total} |"
        check(expected in DRAFT, True)
    sets, gaps = [], []
    for seeds in combinations(range(5), 3):
        flips, _, gap = compare(db, 16, THREE, seeds)
        sets.append(flips)
        gaps.append(gap)
        print("Seeds", seeds, "opposite", len(flips), "endpoint", f"{gap:+.3f}", sorted(flips))
    check(list(map(len, sets)), [12,7,6,10,9,4,9,8,9,6])
    check((len(set.union(*sets)), len(set.intersection(*sets))), (19, 3))
    check((f"{min(gaps):.3f}", f"{max(gaps):.3f}", sum(x>0 for x in gaps)),
          ("-1.689", "0.982", 4))
    print("All ten subsets", sorted(set.intersection(*sets)))
    print("Five individual endpoints", [compare(db, 16, THREE, [n])[2] for n in range(5)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="rewrite screening ledger")
    parser.add_argument("--fd", nargs=3, metavar=("PART6", "PART7_012", "PART7_34"))
    args = parser.parse_args()
    ledger = build()
    path = TABLES / "stage6c_screening.csv"
    if args.write:
        path.write_bytes(ledger.encode("utf-8"))
    check(path.read_text(encoding="utf-8") == ledger, True)
    if args.fd:
        audit(args.fd)
    print("Ledger verified. Raw FD checked:", bool(args.fd))
