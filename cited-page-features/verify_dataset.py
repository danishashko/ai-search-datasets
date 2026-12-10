"""Recompute the headline numbers from the public CSV alone and compare with results.json (if present next to it or one level up).
Within each prompt: binary features = share among cited pages minus share among ranked-only pages;
count features = probability that a cited page beats a ranked-only page (ties count half). Then the mean across prompts.
Usage: python verify_dataset.py [path/to/csv]"""

import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
CSV = (
    Path(sys.argv[1])
    if len(sys.argv) > 1
    else HERE / "organikpi-cited-page-features-2026-12.csv"
)
TYPES = ["listicle", "review", "docs", "forum", "video", "homepage", "product", "other"]
BIN = [
    "ld_any",
    "ld_article",
    "ld_faqpage",
    "ld_howto",
    "ld_product",
    "ld_review",
    "ld_itemlist",
    "ld_breadcrumb",
    "ld_organization",
    "ld_person",
    "microdata_any",
    "byline",
    "author_signal",
    "visible_date",
    "title_year",
    "title_year_current",
    "has_h2",
    "has_table",
    "has_ol",
    "has_ul",
    "lang_en",
] + ["type_" + t for t in TYPES]
CNT = ["words", "h2", "h3", "tables", "ol", "ul", "images", "outbound_links"]


def val(r, k):
    if k.startswith("type_"):
        return int(r["page_type"] == k[5:])
    if k == "lang_en":
        return int(r["lang"] == "en")
    if k.startswith("has_"):
        return int(
            int(
                r[
                    {
                        "has_h2": "h2",
                        "has_table": "tables",
                        "has_ol": "ol",
                        "has_ul": "ul",
                    }[k]
                ]
            )
            > 0
        )
    return int(r[k])


def mean(x):
    return sum(x) / len(x)


by = defaultdict(lambda: defaultdict(lambda: ([], [])))
for r in csv.DictReader(open(CSV, encoding="utf-8")):
    if r["usable"] != "1":
        continue
    side = 1 if r["group"] == "ranked_only" else 0
    by[r["pair"]][r["query"]][side].append(r)

mine = {}
for pair, P in by.items():
    qs = [q for q, (a, b) in P.items() if a and b]
    res = {"prompts": len(qs)}
    for k in BIN:
        res[k] = round(
            100
            * mean(
                [
                    mean([val(x, k) for x in P[q][0]])
                    - mean([val(x, k) for x in P[q][1]])
                    for q in qs
                ]
            ),
            2,
        )
    for k in CNT:
        a_s = []
        for q in qs:
            c, r = [val(x, k) for x in P[q][0]], [val(x, k) for x in P[q][1]]
            a_s.append(
                sum((i > j) + 0.5 * (i == j) for i in c for j in r) / (len(c) * len(r))
            )
        res[k] = round(mean(a_s), 4)
    mine[pair] = res
    print(
        pair,
        "prompts",
        len(qs),
        {
            k: res[k]
            for k in (
                "ld_article",
                "ld_faqpage",
                "has_table",
                "title_year_current",
                "words",
            )
        },
    )

ref = next(
    (p for p in (HERE / "results.json", HERE.parent / "results.json") if p.exists()),
    None,
)
if ref:
    R = json.load(open(ref))
    diffs = 0
    for pair, res in mine.items():
        P = R[pair]["primary"]
        if P["prompts"] != res["prompts"]:
            diffs += 1
            print("DIFF prompts", pair, P["prompts"], res["prompts"])
        for k in BIN + CNT:
            want = (
                P["features"][k]["mean_diff_pp"]
                if k in BIN
                else P["features"][k]["mean_A"]
            )
            if abs(want - res[k]) > 1e-9:
                diffs += 1
                print("DIFF", pair, k, want, res[k])
    print(diffs, "differences against", ref.name)
