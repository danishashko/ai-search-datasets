"""Recompute the headline numbers from the public CSVs only and compare them with results.json. Prints differences; exit 1 if any."""

import csv
import json
import statistics as st
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
DS = HERE
N = "organikpi-llms-txt-adoption-2026-12"
import math


def wilson(k, n, z=1.96):
    if not n:
        return [None, None]
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(100 * (c - h), 1), round(100 * (c + h), 1)]

def pct(k, n):
    return round(100 * k / n, 1) if n else None

def mh(tables):
    """tables: list of (a,b,c,d) with a=exposed&cited, b=exposed&not, c=unexposed&cited, d=unexposed&not."""
    R = S = 0.0
    PR = PSQR = QS = 0.0
    Ea = Va = A = 0.0
    used = 0
    for a, b, c, d in tables:
        n = a + b + c + d
        if n < 2 or (a + b) == 0 or (c + d) == 0:
            continue
        used += 1
        r, s = a * d / n, b * c / n
        P, Q = (a + d) / n, (b + c) / n
        R += r
        S += s
        PR += P * r
        PSQR += P * s + Q * r
        QS += Q * s
        A += a
        Ea += (a + b) * (a + c) / n
        Va += (a + b) * (c + d) * (a + c) * (b + d) / (n * n * (n - 1))
    if not (R and S):
        return dict(strata=used, or_mh=None)
    orr = R / S
    var = PR / (2 * R * R) + PSQR / (2 * R * S) + QS / (2 * S * S)
    se = math.sqrt(var)
    chi = (abs(A - Ea) - 0.5) ** 2 / Va if Va else None
    return dict(
        strata=used,
        or_mh=round(orr, 3),
        ci=[
            round(math.exp(math.log(orr) - 1.96 * se), 3),
            round(math.exp(math.log(orr) + 1.96 * se), 3),
        ],
        cmh_chi2=round(chi, 3) if chi is not None else None,
        p=float(f"{math.erfc(math.sqrt(chi / 2)):.4g}") if chi is not None else None,
    )


KNOWN = ("valid", "invalid", "absent")
R = json.load(open(HERE / "results.json", encoding="utf-8"))
dom = list(csv.DictReader(open(DS / f"{N}-domains.csv", encoding="utf-8")))
pairs = list(csv.DictReader(open(DS / f"{N}-prompt-pairs.csv", encoding="utf-8")))
diff = []


def chk(name, got, want):
    if got != want:
        diff.append((name, got, want))


rk = lambda r: int(r["tranco_rank"]) if r["tranco_rank"] else 10**9
groups = {
    "A_cited": [r for r in dom if r["set_cited"] == "1"],
    "B_ranked_not_cited": [
        r for r in dom if r["set_ranked"] == "1" and r["set_cited"] == "0"
    ],
    "AB_cited_or_ranked": [
        r for r in dom if r["set_cited"] == "1" or r["set_ranked"] == "1"
    ],
    "T_top1k": [r for r in dom if rk(r) <= 1000],
    "T_top10k": [r for r in dom if rk(r) <= 10000],
}
for g, rs in groups.items():
    for key, col in (("llms", "llms_status"), ("full", "llms_full_status")):
        kn = [r for r in rs if r[col] in KNOWN]
        v = sum(r[col] == "valid" for r in kn)
        want = R["m1_adoption"][f"{g}|{key}"]
        chk(f"{g}|{key} n", len(rs), want["n"])
        chk(f"{g}|{key} known", len(kn), want["known"])
        chk(f"{g}|{key} adoption", pct(v, len(kn)), want["adoption"])
        chk(f"{g}|{key} ci", wilson(v, len(kn)), want["ci"])
U = [r for r in dom if r["set_ranked"] == "1" and r["llms_status"] in KNOWN]
w = [r for r in U if r["llms_status"] == "valid"]
wo = [r for r in U if r["llms_status"] != "valid"]
chk(
    "m2 share_with",
    pct(sum(r["set_cited"] == "1" for r in w), len(w)),
    R["m2_crude"]["share_with"],
)
chk(
    "m2 share_without",
    pct(sum(r["set_cited"] == "1" for r in wo), len(wo)),
    R["m2_crude"]["share_without"],
)
tabs = defaultdict(lambda: [0, 0, 0, 0])
for r in U:
    for s in r["segments_ranked"].split("|"):
        ex = r["llms_status"] == "valid"
        ci = s in r["segments_cited"].split("|")
        tabs[s][(0 if ci else 1) if ex else (2 if ci else 3)] += 1
chk("m2 mh segment", mh([tuple(t) for t in tabs.values()]), R["m2_mh_segment"])
for ai in ("copilot_search", "gemini"):
    t = defaultdict(lambda: [0, 0, 0, 0])
    for p in pairs:
        if p["ai_engine"] != ai or p["llms_status"] not in KNOWN:
            continue
        ex = p["llms_status"] == "valid"
        ci = p["cited"] == "1"
        t[p["query"]][(0 if ci else 1) if ex else (2 if ci else 3)] += 1
    key = f"{ai}_vs_{'bing' if ai == 'copilot_search' else 'google'}"
    got = mh([tuple(x) for x in t.values()])
    for k in ("or_mh", "ci", "p", "strata"):
        chk(f"m3 {key} {k}", got.get(k), R["m3_prompt_level"][key].get(k))
for e, col in (("copilot_search", "copilot_answers"), ("gemini", "gemini_answers")):
    x = [int(r[col]) for r in dom if int(r[col]) > 0 and r["llms_status"] == "valid"]
    y = [
        int(r[col])
        for r in dom
        if int(r[col]) > 0 and r["llms_status"] in ("invalid", "absent")
    ]
    chk(f"m4 {e} median_with", st.median(x), R["m4_answers_listing"][e]["median_with"])
    chk(
        f"m4 {e} median_without",
        st.median(y),
        R["m4_answers_listing"][e]["median_without"],
    )
print(f"{len(diff)} differences")
for d in diff:
    print(" ", d)
sys.exit(1 if diff else 0)
