"""Recompute the headline shares from the CSV alone and compare with the published values. Exit 1 on any difference."""
EXPECTED = {"unique": {"dec_copilot_search": {"n": 2141, "blocked": 13, "broken_pct": 0.23, "off_pct": 1.88}, "dec_gemini": {"n": 1282, "blocked": 5, "broken_pct": 0.23, "off_pct": 0.78}, "dec_chatgpt": {"n": 1402, "blocked": 9, "broken_pct": 1.15, "off_pct": 5.38}, "sep_gemini": {"n": 870, "blocked": 2, "broken_pct": 0.92, "off_pct": 3.0}, "sep_copilot_app": {"n": 1422, "blocked": 18, "broken_pct": 3.21, "off_pct": 11.47}, "sep_ai_mode": {"n": 999, "blocked": 23, "broken_pct": 0.41, "off_pct": 2.15}, "sep_chatgpt": {"n": 941, "blocked": 14, "broken_pct": 1.4, "off_pct": 4.85}, "dec_headline": {"n": 3182, "blocked": 16, "broken_pct": 0.22, "off_pct": 1.55}, "sep_all": {"n": 4197, "blocked": 57, "broken_pct": 1.69, "off_pct": 6.09}, "all_primary": {"n": 6869, "blocked": 72, "broken_pct": 1.12, "off_pct": 4.28}}, "weighted": {"dec_copilot_search": {"n": 4415, "blocked": 27, "broken_pct": 0.16, "off_pct": 1.66}, "dec_gemini": {"n": 2208, "blocked": 9, "broken_pct": 0.32, "off_pct": 0.82}, "dec_chatgpt": {"n": 2643, "blocked": 19, "broken_pct": 1.14, "off_pct": 5.34}, "sep_gemini": {"n": 1384, "blocked": 3, "broken_pct": 0.65, "off_pct": 2.39}, "sep_copilot_app": {"n": 2398, "blocked": 31, "broken_pct": 2.62, "off_pct": 10.52}, "sep_ai_mode": {"n": 2059, "blocked": 54, "broken_pct": 0.25, "off_pct": 1.85}, "sep_chatgpt": {"n": 1518, "blocked": 20, "broken_pct": 1.34, "off_pct": 5.07}, "dec_headline": {"n": 6623, "blocked": 36, "broken_pct": 0.21, "off_pct": 1.38}, "sep_all": {"n": 7359, "blocked": 108, "broken_pct": 1.32, "off_pct": 5.45}, "all_primary": {"n": 13982, "blocked": 144, "broken_pct": 0.79, "off_pct": 3.51}}}

import csv
import json
import sys
from collections import Counter
from pathlib import Path

H = Path(__file__).parent
CSV = H / "organikpi-ai-citation-link-health-2026-12.csv"
BROKEN = {"dead_domain", "not_found", "server_error", "soft_404", "redirect_homepage"}
OFF = BROKEN | {"redirect_elsewhere"}
rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
url_cls = {r["cited_url"]: r["link_class"] for r in rows}


def pct(classes, S):
    c = Counter(classes)
    res = len(classes) - c["blocked_unknown"]
    return round(100 * sum(c[k] for k in S) / res, 2)


def groups():
    g = {}
    for w, e in {(r["wave"], r["engine"]) for r in rows}:
        g[f"{w}_{e}"] = lambda r, w=w, e=e: r["wave"] == w and r["engine"] == e
    g["dec_headline"] = lambda r: (
        r["wave"] == "dec" and r["engine"] in ("copilot_search", "gemini")
    )
    g["sep_all"] = lambda r: r["wave"] == "sep"
    g["all_primary"] = lambda r: r["primary"] == "true"
    return g


res = EXPECTED
diffs = checked = 0
for name, sel in groups().items():
    sub = [r for r in rows if sel(r)]
    uniq = [url_cls[u] for u in {r["cited_url"] for r in sub}]
    wtd = [r["link_class"] for r in sub]
    for kind, cls in (("unique", uniq), ("weighted", wtd)):
        exp = res[kind][name]
        got = dict(
            n=len(cls),
            blocked=Counter(cls)["blocked_unknown"],
            broken_pct=pct(cls, BROKEN),
            off_pct=pct(cls, OFF),
        )
        for k, v in got.items():
            checked += 1
            if exp[k] != v:
                diffs += 1
                print("DIFF", kind, name, k, exp[k], v)
print(f"{checked} values checked, {diffs} differences")
sys.exit(1 if diffs else 0)
