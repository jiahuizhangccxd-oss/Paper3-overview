"""Rebuild the Stage 6E figures and single-file reading edition. Python 3.9+, Pandoc 3."""
import argparse
import base64
import hashlib
import re
import subprocess
from decimal import Decimal as D, ROUND_HALF_UP
from html import escape
from pathlib import Path
from statistics import mean
from xml.etree import ElementTree as ET

from reproduce_stage2c import load_cells, contrast, ORDERS, PAIRS, SEEDS
from reproduce_stage3c import ROOT, read
from reproduce_stage5b import MLP

DRAFT = ROOT / "paper/draft"
FIG = ROOT / "paper/figures"
NAVY, TEAL, RUST, GREY = "#122e46", "#006e70", "#a84319", "#43586a"
PALE, SOFT, RULE = "#edf3f7", "#e3f3ef", "#b9cbd4"
WHITE = "#ffffff"


def fmt(n, signed=True):
    v = D(n).quantize(D(".01"), rounding=ROUND_HALF_UP)
    return (f"{v:+.2f}" if signed else f"{v:.2f}").replace("-", "−")


class Plot:
    def __init__(self, height, title, desc):
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{height}" '
            f'viewBox="0 0 1000 {height}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>',
            '<g font-family="Noto Sans CJK SC, Microsoft YaHei, PingFang SC, sans-serif">']
        self.box(0, 0, 1000, height, WHITE)

    def box(self, x, y, w, h, c, stroke="none", r=0):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" '
                          f'stroke="{stroke}" rx="{r}"/>')

    def label(self, x, y, s, size=20, c=NAVY, bold=False, a="start"):
        self.parts.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{size}" '
                          f'font-weight="{700 if bold else 400}" fill="{c}">{escape(s)}</text>')

    def line(self, x, y, u, v, c=RULE, w=1, dashed=False):
        dash = ' stroke-dasharray="10 6"' if dashed else ''
        self.parts.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" '
                          f'stroke-width="{w}"{dash}/>')

    def arrow(self, x, y, u, c=NAVY):
        self.line(x, y, u-8, y, c, 3)
        self.parts.append(f'<path d="M{u} {y}l-12 -7v14Z" fill="{c}"/>')

    def marker(self, x, y, shift):
        if shift:
            self.parts.append(f'<path d="M{x} {y-7}l7 7 -7 7 -7 -7Z" fill="{RUST}"/>')
        else:
            self.parts.append(f'<circle cx="{x}" cy="{y}" r="10" stroke="{TEAL}" '
                              'stroke-width="3" fill="white"/>')

    def save(self, filename):
        (FIG / filename).write_text("\n".join(self.parts+["</g></svg>", ""]), encoding="utf8")


def framework():
    g = Plot(660, "图 1　训练起点与无标签部署的交叉对照",
             "同一训练起点分出冻结和更新两份副本。更新只影响后续批次，真值只用于事后评价。")
    g.box(12, 10, 976, 85, NAVY, r=8)
    g.label(34, 45, "RQ1   固定传感器配置", 24, WHITE, True)
    g.label(34, 77, "振动、声学、声振联合分别重复下图。固定目标样本、批次顺序和评分窗口。", 21, WHITE)
    for x, s in [(29, "源域训练"), (282, "冻结路径"), (569, "更新路径　·　先预测后更新")]:
        g.label(x, 139, s, 23, NAVY, True)
    for i, (name, f, t) in enumerate([("常规训练", "F₀", "T₀"), ("域泛化训练", "F₁", "T₁")]):
        y = 158+142*i
        for x, w, c in [(12, 174, PALE), (260, 219, PALE), (554, 434, SOFT)]:
            g.box(x, y, w, 116, c, RULE, 6)
        g.label(99, y+46, name, 23, NAVY, True, "middle")
        g.label(99, y+83, f"起点 {i}", 21, GREY, False, "middle")
        g.line(186, y+58, 215, y+58, NAVY, 3)
        g.arrow(215, y+58, 257)
        g.line(215, y+58, 215, y+128, TEAL, 3)
        g.line(215, y+128, 515, y+128, TEAL, 3)
        g.line(515, y+128, 515, y+58, TEAL, 3)
        g.arrow(515, y+58, 551, TEAL)
        g.label(369, y+46, f+"   逐批预测", 23, NAVY, True, "middle")
        g.label(369, y+83, "保留源模型状态", 20, GREY, False, "middle")
        g.label(575, y+42, t+"   本批预测并记录", 23, TEAL, True)
        g.label(575, y+85, "无标签更新", 21, TEAL, True)
        g.arrow(696, y+78, 780, TEAL)
        g.label(796, y+85, "下一批预测", 21, TEAL, True)
    g.label(24, 469, "回放权限", 21, RUST, True)
    g.label(151, 469, "分别注明能否保留目标历史、能否调用离线样本及其标签。不同权限分开比较。", 19)
    g.line(12, 489, 988, 489)
    g.box(13, 513, 167, 48, PALE, r=4)
    g.label(96, 545, "目标真实标签", 20, NAVY, True, "middle")
    g.arrow(180, 537, 234)
    g.label(249, 545, "事后评分", 22, NAVY, True)
    g.label(367, 545, "四条路径使用同一批样本的预测记录，按工况和类别配对。", 20)
    g.box(12, 585, 480, 64, NAVY, r=6)
    g.box(506, 585, 482, 64, TEAL, r=6)
    g.label(252, 625, "RQ2   逐类比较冻结与更新的漏报和误报", 21, WHITE, True, "middle")
    g.label(747, 625, "RQ3   比较两行增益  (T₁ − F₁) − (T₀ − F₀)", 21, WHITE, True, "middle")
    g.save("fig1_framework.svg")


def modalities():
    data = read("stage2b_comparisons.csv")
    g = Plot(882, "图 3　独立识别与遮挡损失", "九个任务的独立准确率差均为负，遮挡损失差均为正。下表区分各研究可配对的范围。")
    g.label(20, 39, "A    电流减声学", 25, NAVY, True)
    g.label(973, 39, "电机任务  ·  准确率百分点", 21, GREY, False, "end")
    x0 = 623
    g.label(x0-30, 86, "独立准确率差    ←", 22, TEAL, True, "end")
    g.label(x0+30, 86, "→    遮挡损失差", 22, RUST, True)
    for k in range(-40, 21, 10):
        x = x0+10*k
        g.line(x, 110, x, 479, NAVY if not k else RULE, 2 if not k else 1)
        g.label(x, 505, str(k).replace("-", "−"), 18, GREY, False, "middle")
    for t in range(1, 10):
        v = {r["comparison"]: D(r["comparison_pct"]) for r in data
             if r["stage_id"] == "A02" and r["stratum"] == f"T{t}"}
        a, b = v["Current"]-v["Acoustic"], v["Mask acoustic"]-v["Mask current"]
        assert a < 0 < b
        y = 128+41*(t-1)
        g.label(112, y+7, f"T{t}", 20, NAVY, True)
        for d, c in [(a, TEAL), (b, RUST)]:
            x = x0+10*d
            g.box(min(x, x0), y-10, abs(10*d), 20, c)
            g.label(x+(-9 if d < 0 else 9), y+7, fmt(d), 19, c, True, "end" if d < 0 else "start")
    for y, s in [(197, "恒定"), (340, "循环变速"), (442, "循环负载")]:
        g.label(54, y, s, 19, GREY, True, "middle")
    for y in [272, 395]:
        g.line(12, y, 988, y)
    g.label(20, 553, "B    现有实验能比较到哪一层？", 24, NAVY, True)
    rows = [
        ("研究与出处", "可对照的结果", "回答同一故障跨工况问题还需"),
        ("Xia 等  ·  表 6、7", "九项任务的独立识别与遮挡损失", "同一故障跨工况的单模态召回率"),
        ("Zhao 等  ·  表 6、7，图 10", "十二项独立模型结果及 T5 联合分类头", "独立模型分工况的逐类结果"),
        ("Kaya 等  ·  表 6、8", "四个留出工作点的宏平均 F1", "逐故障的独立模态对照"),
        ("Ali 等  ·  图 5、6", "同一定子任务的分信号类别结果", "第二工况与可配对样本"),
        ("Wang 等  ·  表 11、12", "留一转速准确率与单速逐类指标", "相同留出划分的独立模态结果")]
    for i, row in enumerate(rows):
        y = 576+49*i
        g.box(12, y, 976, 49, NAVY if not i else PALE if i % 2 else WHITE)
        for x, s in zip([24, 284, 661], row):
            g.label(x, y+32, s, 19, NAVY if i else WHITE, not i)
    g.line(12, 870, 988, 870)
    g.save("fig3_modalities.svg")


def tent(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != "74454036da6b25cb0f2036eb158452dac946e975f3444a90797ea7a057089268":
        raise ValueError("Expected the Part 6 v1.0.0 tta.csv recorded in Stage 2C")
    cells = load_cells(path)
    g = Plot(916, "图 4　训练增强对冻结与 Tent 终点的影响",
             "每格十方向、三种子。按类连续和 α 为 0.1 时，三个种子的终点差并不同号。")
    g.label(22, 37, "宏平均 F1（0–100）", 23, NAVY, True)
    for x, shift, name in [(392, False, "常规训练"), (674, True, "偏移增强训练")]:
        g.line(x, 29, x+83, 29, RUST if shift else TEAL, 4, shift)
        g.marker(x+42, 29, shift)
        g.label(x+100, 37, name, 21, NAVY, True)
    names = ["A    随机打乱", "B    Dirichlet   α = 1", "C    Dirichlet   α = 0.1", "D    按类连续"]
    for i, order in enumerate(ORDERS):
        f0, t0, f1, t1, _, _, interaction, gap = contrast(cells, order, "tent", PAIRS)
        seeds = [mean(cells[order, p, s, "shift", "tent"]-cells[order, p, s, "none", "tent"]
                      for p in PAIRS) for s in SEEDS]
        assert fmt(gap) == fmt(mean(seeds))
        print(order, "T1-T0", fmt(gap), "by seed", *map(fmt, seeds))
        x, y = 10+(i % 2)*500, 63+(i//2)*396
        g.box(x, y, 480, 380, WHITE, RULE, 7)
        g.box(x+1, y+1, 478, 48, PALE, r=6)
        g.label(x+17, y+33, names[i], 22, NAVY, True)
        g.label(x+463, y+33, ("近零均差 " if i == 2 else "终点差 ")+fmt(gap), 20, RUST, True, "end")
        def pos(v):
            return round(y+70+(100-v)*D("2.05"), 3)
        for k in [20, 40, 60, 80, 100]:
            h = pos(k)
            g.line(x+63, h, x+455, h)
            g.label(x+49, h+6, str(k), 18, GREY, False, "end")
        for shift, left, right in [(False, f0, t0), (True, f1, t1)]:
            g.line(x+163, pos(left), x+353, pos(right), RUST if shift else TEAL, 4, shift)
        for u, a, b, s in [(163, f0, f1, "冻结"), (353, t0, t1, "Tent")]:
            g.marker(x+u, pos(a), False)
            g.marker(x+u, pos(b), True)
            g.label(x+u, y+264, s, 20, NAVY, True, "middle")
            for v, dx, shift in [(a, -46, False), (b, 46, True)]:
                g.marker(x+u+dx-29, y+292, shift)
                g.label(x+u+dx+12, y+299, fmt(v, False), 19, RUST if shift else TEAL, True, "middle")
        g.line(x+17, y+319, x+463, y+319)
        g.label(x+240, y+356, f"交互差 {fmt(interaction)}    ·    终点差范围 {fmt(min(seeds))} 至 {fmt(max(seeds))}", 18, GREY, True, "middle")
    g.label(500, 895, "每个面板含 3 个种子  ·  每个种子先取 10 个方向均值  ·  终点差范围按种子统计", 20, NAVY, True, "middle")
    g.save("fig4_tent.svg")


def table_check(md):
    assert fmt(mean(map(D, MLP))/10, False) == "84.94"
    for method, score in [("Without Replay", "85.15"), ("Proposed", "99.69")]:
        rows = [r for r in read("stage2b_comparisons.csv") if r["stage_id"] == "A16" and r["comparison"] == method]
        assert len(rows) == 36
        assert fmt(mean(D(r["reference_pct"]) for r in rows), False) == "96.01"
        assert fmt(mean(D(r["comparison_pct"]) for r in rows), False) == score
        assert f"| 84.94 | 原表缺列 | 96.01 | {score} |" in md


CSS = """
*{box-sizing:border-box}
html{color:#172c3c;background:#f2f5f6;font:17px/1.88 "Noto Sans CJK SC","PingFang SC","Microsoft YaHei",sans-serif}
body{max-width:1080px;margin:0 auto;background:white;padding:3rem 4rem;overflow-wrap:anywhere}
h1,h2,h3,strong,caption{color:#112f47}
h1{font-size:1.93rem;letter-spacing:.01em;line-height:1.5;margin:.25em 0 .85em}
h2{margin:2em 0 .75em;font-size:1.47rem;line-height:1.5;border-top:2px solid #175f63;padding-top:.7em}
h3{font-size:1.13rem;margin:1.55em 0 .5em;line-height:1.6}
p{margin:.85em 0}a{color:#006364;text-underline-offset:.2em;text-decoration-thickness:1px}
nav{display:flex;flex-wrap:wrap;gap:.4em 1.15em;padding:.8em 0;border-block:1px solid #bdd0d3;font-size:.91rem}
summary{cursor:pointer;font-size:.91em;color:#006364;padding-top:.45em}
nav a,.citation a{text-decoration:none}a:hover{text-decoration:underline}
strong{font-weight:700}figure{margin:2em auto 1.3em}img{display:block;width:100%;height:auto}
figcaption,.note{color:#334e60;font-size:.91em;line-height:1.7;margin-top:.6em}
figure, tr, .csl-entry, math[display=block]{break-inside:avoid}
figure:target,table:target,.csl-entry:target,h2:target,h3:target{background:#f3f7df}
.sheet{margin:1.8rem 0 .65rem;overflow-x:auto}
table{width:100%;border-collapse:collapse;line-height:1.55;font-size:.875rem;font-variant-numeric:tabular-nums}
caption{font-weight:700;text-align:left;padding-bottom:.65em;font-size:1.09em}
thead{border-top:2px solid #17374e;border-bottom:1px solid #456473;background:#edf4f5}
th,td{text-align:left;padding:.55em .55em;vertical-align:top;border-bottom:1px solid #d6e2e6}
tbody tr:last-child td{border-bottom:1.5px solid #17374e}
td.num,th.num{text-align:right}td.num{white-space:nowrap}
#tab-6a th:first-child{width:26%}#tab-6a th:last-child{width:34%}
#tab-6a td:not(:first-child):not(:last-child),#tab-6a th:not(:first-child):not(:last-child){text-align:center}
#tab-6a td[colspan]{color:#43586a;background:#f4f7f8}
.math.display{display:block;overflow-x:auto;max-width:100%}
#tab-3b th:not(:first-child){white-space:nowrap}
code{font-size:.92em}math[display=block]{padding:.45em 0;overflow-x:auto}
.citation{font-size:.94em}.csl-entry{padding-left:1.55em;text-indent:-1.55em;margin-bottom:.9em;line-height:1.6;font-size:.9em}
small{color:#415d64;font-size:.92em}
@media screen and (max-width:800px){
 body{padding:1.1rem}html{font-size:16px}h1{font-size:1.58rem}.sheet table{min-width:730px}
 figure{overflow-x:auto}img{min-width:660px}figcaption{position:sticky;left:0}
}
@page{size:A4;margin:18mm 17.5mm}
@media print{
 html,body{background:white;color:#101921;font-size:10.5pt;line-height:1.64;margin:0;padding:0;max-width:none}
 nav,details{display:none}a{color:inherit;text-decoration:none}h1,h2,h3,caption,thead{break-after:avoid}
 h2{margin-top:1.25em}h3{margin-top:1em}p{widows:2;orphans:2}
 .sheet,math[display=block]{overflow:visible}table{font-size:8.6pt;line-height:1.44}
 td,th{padding:.37em .35em}.sheet{break-inside:avoid}figure{margin:1em 0}
 .note,figcaption{font-size:9pt}#bibliography{break-before:page}
}
"""


def standalone(md):
    # Keep source links in Markdown. Drop editorial pointers from the reading edition.
    md = re.sub(r"见\[[^]\n]+\]\(\.\./\.\./[^)]+\)。", "", md)
    md = re.sub(r"(?<!!)\[([^]\n]+)\]\(\.\./\.\./[^)]+\)", r"\1", md)
    args = ["pandoc", "-f", "markdown-implicit_figures", "-t", "html5", "--wrap=none",
            "--fail-if-warnings", "--mathml", "--citeproc", "--bibliography=../../references/references.bib",
            "-M", "link-citations=true", "-M", "reference-section-title=参考文献"]
    body = subprocess.run(args, cwd=DRAFT, input=md, text=True, encoding="utf8",
                          check=True, capture_output=False, stdout=subprocess.PIPE).stdout
    title = md.splitlines()[0][2:]
    body = body.replace('<h1 class="unnumbered" id="bibliography">参考文献</h1>',
                        '<h2 id="bibliography">参考文献</h2>')
    headings = re.findall(r'<h2 id="([^"]*)">(.*?)</h2>', body)
    nav = "".join(f'<a href="#{k}">{s.split(" ")[0] if s[0].isdigit() else s.split("　")[0]}</a>'
                  for k, s in headings)
    body = body.replace(">"+title+"</h1>", ">"+title.replace("？", "？<br>")+"</h1>")
    body = body.replace('</h1>', f'</h1>\n<nav aria-label="目录">{nav}</nav>', 1)
    body = body.replace('<p><strong>注</strong>', '<p class="note"><strong>注</strong>')

    def figure(m):
        path, alt, num, cap = m.groups()
        svg = (DRAFT / path).read_bytes()
        root = ET.fromstring(svg)
        assert root.get("width") == "1000" and path.startswith("../figures/fig"+num+"_")
        assert min(map(int, re.findall(rb'font-size="(\d+)"', svg))) >= 18
        assert not re.search(rb'<script|<image|href=', svg)
        src = base64.b64encode(svg).decode("ascii")
        return (f'<figure id="fig-{num}"><img alt="{alt}" src="data:image/svg+xml;base64,{src}">'
                f'<figcaption><strong>图 {num}　{cap}</figcaption></figure>')

    body, count = re.subn(r'<p><img src="([^"]+)" alt="([^"]*)" /></p>\n<p><strong>图 (\d)　(.*?)</p>', figure, body)
    assert count == 4

    def table(m):
        num, extra, label, table_html = m.groups()
        key = num + ("-s" if extra else "")
        table_html = re.sub(r"<colgroup>.*?</colgroup>", "", table_html, flags=re.S)
        table_html = re.sub(r'<td>([+−\d][\d,+−./% → ]*)</td>', r'<td class="num">\1</td>', table_html)
        if key == "6a":
            for reason in ["仅代码", "指标不匹配", "未获全文"]:
                assert ("<td>"+reason+"</td>\n")*4 in table_html
                table_html = table_html.replace(("<td>"+reason+"</td>\n")*4,
                                                f'<td colspan="4">{reason}</td>\n')
        table_html = table_html.replace("<th>", '<th scope="col">')
        return (f'<div class="sheet"><table id="tab-{key}"><caption>表 {num}{extra or ""}　{label}</caption>'
                f'{table_html}</table></div>')

    body, count = re.subn(r'<p><strong>表 (\d[a-c]?)( 附表)?　([^\n]+?)</strong></p>\n<table[^>]*>(.*?)</table>',
                          table, body, flags=re.S)
    assert count == 16
    bib = (ROOT / "references/references.bib").read_text(encoding="utf8")
    versions = {key: "arXiv 作者稿" if key == "Liu2026CGSA" else "arXiv 预印本"
                for key in re.findall(r'@misc\{([^,]+),', bib)}
    versions.update(Xu2026Fusion="在线发表于 2026-12-05", Lin2027OOD="在线发表于 2026-09-28，卷年 2027")
    for key, label in versions.items():
        body = re.sub(r'(<div id="ref-'+key+r'"[^>]*>\n[^\n]+)', r'\1 <small>〔'+label+'〕</small>', body)

    # Cross-link only unambiguous in-paper references. Original table numbers in citations stay untouched.
    sections = {n: anchor for anchor, n in re.findall(r'<h3 id="([^"]+)">(\d\.\d) ', body)}
    def link_section(m):
        n = m.group(1)
        return f'<a href="#{sections[n]}">§{n}</a>' if n in sections else m[0]
    def local_refs(m):
        p = m[0]
        if 'class="citation"' not in p:
            p = re.sub(r'§(\d\.\d)(?![\d.])', link_section, p)
            p = re.sub(r'表 ([356][abc])( 附表)?(?![a-z])',
                       lambda x: '<a href="#tab-'+x[1]+('-s' if x[2] else '')+'">'+x[0]+'</a>', p)
        return p
    body = re.sub(r'<p>.*?</p>', local_refs, body)
    for n, tail in [(1, " 因此"), (2, "，扩展"), (2, "）。未取得"), (3, "B 将"), (3, " 未将"),
                    (3, "）"), (3, " 的任务划分"), (4, " 把"), (4, " 共用"), (4, " 仅用")]:
        body = body.replace(f"图 {n}"+tail, f'<a href="#fig-{n}">图 {n}</a>'+tail)
    for n, tail in [(1, " 展示"), (4, " 的 DtCC"), (4, "。逐方向"), (4, " 与 §"), (7, " 另行"),
                    (8, " 另按"), (8, " 按主张")]:
        body = body.replace(f"表 {n}"+tail, f'<a href="#tab-{n}">表 {n}</a>'+tail)
    destinations = re.findall(r'<(?:table|figure) id="([^"]+)"', body)
    shortcuts = []
    for key in destinations:
        label = key.replace("tab-", "表 ").replace("fig-", "图 ").replace("-s", " 附表")
        shortcuts.append(f'<a href="#{key}">{label}</a>')
    index = '<details><summary>图表索引</summary><nav aria-label="图表">'+"".join(shortcuts)+'</nav></details>'
    body = body.replace('</nav>', '</nav>'+index, 1)
    ids = re.findall(r' id="([^"]+)"', body)
    assert len(ids) == len(set(ids))
    assert set(re.findall(r'href="#([^"]+)"', body)) <= set(ids)
    assert not re.search(r'href="(?!#|https?://)|\.\./|Paper3-overview|Stage \d|\[@|<script', body)
    refs = set(re.findall('id="ref-([^"]+)"', body))
    assert refs == set(re.findall('href="#ref-([^"]+)"', body)) and len(refs) == 55
    print("References", len(refs), "MathML", body.count("<math "), "Tables", count)
    page = ('<!doctype html>\n<html lang="zh-CN"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{escape(title)}</title><style>{CSS}</style></head>\n'
            f'<body><main>\n{body}</main></body></html>\n')
    (DRAFT / "review.html").write_text(page, encoding="utf8")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--fd", type=Path, help="Original Part 6 tta.csv for regenerating the SVGs")
    args = cli.parse_args()
    manuscript = (DRAFT / "main.md").read_text(encoding="utf8")
    table_check(manuscript)
    if args.fd:
        tent(args.fd)
        framework()
        modalities()
    standalone(manuscript)
