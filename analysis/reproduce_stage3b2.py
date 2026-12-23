"""Recompute within-study contrasts. Python 3.8+, standard library only."""
import csv
from collections import Counter
from decimal import Decimal as D
from pathlib import Path

TABLES = Path(__file__).resolve().parents[1] / "tables"


def rows(name):
    with (TABLES / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def audit():
    pool = {r["key"]: r for r in rows("stage3b_screening.csv") if r["decision"] in {"F", "U"}}
    review = rows("stage3b2_review.csv")
    assert len(pool) == len(review) == 33 and set(pool) == {r["key"] for r in review}
    for r in review:
        old = pool[r["key"]]
        assert (old["positions"], old["decision"]) == (r["positions"], r["prior_decision"])
    print("Full text:", sum(r["access"].startswith("全文") for r in review))
    print(Counter((r["prior_decision"], r["disposition"]) for r in review))


# Dong et al., arXiv:2605.06643v1, Tables 2 & 10. Accuracy in 0.01 pp.
# First four columns hold out D1 to D4 in order. Next twelve sort by source,
# then target, omitting self pairs. Published means and Oracle are excluded.
HUST = {
    "ERM": [4225, 8392, 7625, 7717, 4508, 1200, 492, 5000, 5892, 5067, 2142, 5825, 8017, 1800, 3783, 7425],
    "RNA-Net": [4350, 8458, 7325, 7958, 5608, 1283, 175, 5158, 5208, 4875, 2700, 6292, 8092, 2108, 4083, 7433],
    "SimMMDG": [4233, 8850, 8242, 8208, 5125, 1600, 1467, 4475, 6883, 6317, 2450, 7175, 8183, 1700, 4800, 7667],
    "MOOSA": [5108, 9300, 8492, 8392, 4950, 1858, 1150, 5592, 6683, 5800, 2667, 6317, 8283, 1467, 4692, 7525],
    "CMRF": [4742, 8792, 8367, 8075, 4950, 1758, 1667, 5142, 6042, 4633, 2117, 5125, 7650, 1725, 4225, 7883],
    "NEL": [4697, 8050, 7653, 7819, 5739, 2092, 1786, 5339, 5694, 4717, 2486, 5200, 7589, 1839, 3236, 7228],
    "JAT": [4422, 8236, 7736, 7958, 5820, 1639, 1095, 4419, 5878, 5770, 2206, 5842, 8067, 1817, 4264, 7636],
    "MBCD": [4289, 8372, 7931, 7064, 6333, 2319, 1814, 3825, 6681, 5394, 1769, 6658, 6672, 1525, 4355, 7011],
    "GMP": [4745, 9166, 8917, 8161, 5867, 1736, 1419, 5011, 6378, 5933, 1700, 5803, 8292, 1797, 3905, 7761],
}


def hust():
    assert len(HUST) == 9 and all(len(v) == 16 for v in HUST.values())
    for start, end in [(0, 4), (4, 16)]:
        counts = Counter()
        for method, values in HUST.items():
            if method == "ERM":
                continue
            delta = [values[i] - HUST["ERM"][i] for i in range(start, end)]
            signs = Counter((v > 0) - (v < 0) for v in delta)
            counts.update(signs)
            print("D01", end-start, method, signs[1], f"{D(sum(delta))/len(delta)/100:+.2f}",
                  "pp by task:", " ".join(f"{v/100:+.2f}" for v in delta))
        print("D01 signs:", counts)


def fusion():
    # Kaya et al. Tables 6 and 8, Macro-F1 in 0.0001. Order as in Table 6.
    for name, vib, early in [
        ("T6 1D", [7103, 9266, 8706, 9288], [7474, 9016, 8777, 9115]),
        ("T6 STFT", [5799, 8973, 9085, 9483], [6246, 8958, 9323, 9490]),
        ("T8 1D", [6162, 9048, 7409, 7991], [7378, 8983, 8896, 9248]),
    ]:
        print("C02", name, [(e-v)/100 for v, e in zip(vib, early)])


def recall_bounds(acc, p):
    # p is the scored healthy fraction. Accuracy and recall are percentages.
    return max(0, (acc-100*p)/(1-p)), min(100, acc/(1-p))


def injection():
    data = [r for r in rows("stage2b_comparisons.csv") if r["stage_id"] == "A16"]
    assert len(data) == len({(r["stratum"], r["comparison"]) for r in data}) == 72
    for comparison in ("Without Replay", "Proposed"):
        group = [r for r in data if r["comparison"] == comparison]
        assert len(group) == 36
        for r in group:
            assert r["reference"] == "Frozen DANN" and r["metric"] == "Acc"
            p = D(r["stratum"].split("%")[0])/100
            a, b = D(r["reference_pct"]), D(r["comparison_pct"])
            low, high = recall_bounds(a, p)[0], recall_bounds(b, p)[1]
            # Lower bound on frozen minus updated recall. For positive
            # differences, increasing p to p+0.01 weakens the bound.
            q = p+D("0.01")
            safe = recall_bounds(a-D("0.05"), q)[0] - recall_bounds(b+D("0.05"), q)[1]
            if low > high:
                print("A16", comparison, r["stratum"], f"drop >= {low-high:.2f} pp",
                      f"(sensitivity {max(0, safe):.2f})", f"bounds {low:.2f} / {high:.2f}")


if __name__ == "__main__":
    audit()
    fusion()
    hust()
    injection()
