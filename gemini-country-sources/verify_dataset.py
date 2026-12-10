"""Recompute the post's numbers from the public CSV alone and compare with results.json."""

import csv
import itertools
import json
import random
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NAME = "organikpi-gemini-country-sources-2026-12"
R = list(csv.DictReader(open(f"{NAME}.csv", encoding="utf-8")))
J = json.load(open(f"{NAME}.json", encoding="utf-8"))["rows"]
print("json==csv", [{k: str(v) for k, v in x.items()} for x in J] == R, "rows", len(R))
ref = json.load(open("results.json", encoding="utf-8"))
CC = ["US", "GB", "DE", "IL"]
PAIRS = list(itertools.combinations(CC, 2))
bad = 0


def eq(n, a, b, tol=0.051):
    global bad
    ok = abs(a - b) <= tol if isinstance(a, float) or isinstance(b, float) else a == b
    if not ok:
        bad += 1
        print("DIFF", n, a, b)


def sp(s):
    return set(s.split("|")) if s else set()


ok = [x for x in R if x["status"] == "ok"]
ids = sorted({int(x["prompt_index"]) for x in R})
seg = {int(x["prompt_index"]): x["segment"] for x in R}
S = {k: {} for k in ("domains", "brand_keys", "brand_names")}
for x in ok:
    for k in S:
        S[k][x["country"], int(x["run"]), int(x["prompt_index"])] = sp(x[k])


def jac(a, b):
    if a is None or b is None or (not a and not b):
        return None
    return len(a & b) / len(a | b)


def mean(v):
    v = [x for x in v if x is not None]
    return sum(v) / len(v) if v else None


def boot(vals, n=10000, seed=7):
    rng = random.Random(seed)
    k = len(vals)
    ms = sorted(sum(rng.choice(vals) for _ in range(k)) / k for _ in range(n))
    return [ms[int(0.025 * n)], ms[int(0.975 * n) - 1]]


def rows(D, pids):
    out = {}
    for i in pids:
        out[i] = {}
        for a, b in PAIRS:
            xs = [D.get((c, r, i)) for c in (a, b) for r in (1, 2)]
            if any(x is None for x in xs):
                continue
            w = mean([jac(D[a, 1, i], D[a, 2, i]), jac(D[b, 1, i], D[b, 2, i])])
            bt = mean([jac(D[a, r, i], D[b, s, i]) for r in (1, 2) for s in (1, 2)])
            if w is None or bt is None:
                continue
            out[i][a, b] = (w, bt, w - bt)
    return out


def check(name, D, o, pids, pairs=True):
    rw = rows(D, pids)
    if pairs:
        for p in PAIRS:
            v = [rw[i][p] for i in pids if p in rw[i]]
            k = "-".join(p)
            eq(f"{name} {k} n", len(v), o[k]["n"])
            eq(
                f"{name} {k} within",
                round(100 * mean([x[0] for x in v]), 1),
                o[k]["within"],
            )
            eq(
                f"{name} {k} between",
                round(100 * mean([x[1] for x in v]), 1),
                o[k]["between"],
            )
            eq(f"{name} {k} gap", round(100 * mean([x[2] for x in v]), 1), o[k]["gap"])
            for a, b in zip(boot([x[2] for x in v]), o[k]["ci"]):
                eq(f"{name} {k} ci", round(100 * a, 1), b)
        o = o["pooled"]
    pooled = [mean([x[2] for x in rw[i].values()]) for i in pids if rw[i]]
    eq(f"{name} pooled n", len(pooled), o["n"])
    eq(f"{name} pooled gap", round(100 * mean(pooled), 1), o["gap"])
    eq(
        f"{name} pooled within",
        round(
            100 * mean([mean([x[0] for x in rw[i].values()]) for i in pids if rw[i]]), 1
        ),
        o["within"],
    )
    eq(
        f"{name} pooled between",
        round(
            100 * mean([mean([x[1] for x in rw[i].values()]) for i in pids if rw[i]]), 1
        ),
        o["between"],
    )
    for a, b in zip(boot(pooled), o["ci"]):
        eq(f"{name} pooled ci", round(100 * a, 1), b)


check("domains", S["domains"], ref["m1_domains"], ids)
check("brands", S["brand_keys"], ref["m2_brands"], ids)
check("names", S["brand_names"], ref["m2_brand_names"], ids)
for c in CC:
    w = [
        jac(S["domains"][c, 1, i], S["domains"][c, 2, i])
        for i in ids
        if (c, 1, i) in S["domains"] and (c, 2, i) in S["domains"]
    ]
    eq(f"within {c}", round(100 * mean(w), 1), ref["m1_within_by_country"][c])
    xs = [x for x in ok if x["country"] == c]
    n = len(xs)
    ent = [d for x in xs for d in sp(x["domains"])]
    for k, t in (("GB", ".uk"), ("DE", ".de"), ("IL", ".il")):
        eq(
            f"local {c} {k}",
            round(100 * sum(d.endswith(t) for d in ent) / len(ent), 1),
            ref["m3_local"][c][k]["entry_share"],
        )
        eq(
            f"local ans {c} {k}",
            round(
                100 * sum(any(d.endswith(t) for d in sp(x["domains"])) for x in xs) / n,
                1,
            ),
            ref["m3_local"][c][k]["answers_with"],
        )
    sig = ref["m4_signals"][c]
    eq(f"answers {c}", n, sig["answers"])
    cur = Counter(k for x in xs for k in sp(x["currencies"]))
    for k in ("USD", "GBP", "EUR", "ILS"):
        eq(f"cur {c} {k}", round(100 * cur[k] / n, 1), sig["currency"][k])
    nm = Counter(k for x in xs for k in sp(x["countries_named"]))
    for k in CC:
        eq(f"named {c} {k}", round(100 * nm[k] / n, 1), sig["country_named"][k])
    lg = Counter(x["language"] for x in xs)
    for k, v in sig["language"].items():
        eq(f"lang {c} {k}", round(100 * lg[k] / n, 1), v)
    eq(
        f"mean domains {c}",
        round(sum(len(sp(x["domains"])) for x in xs) / n, 2),
        sig["mean_domains"],
        0.006,
    )
    eq(f"no domains {c}", sum(not x["domains"] for x in xs), sig["no_domains"])
    eq(f"words {c}", round(sum(int(x["words"]) for x in xs) / n), sig["mean_words"])
for s, o in ref["m5_segments"].items():
    pids = [i for i in ids if seg[i] == s]
    eq(f"seg {s} prompts", len(pids), o["prompts"])
    check(f"seg {s} domains", S["domains"], o["domains"], pids, pairs=False)
    check(f"seg {s} brands", S["brand_keys"], o["brands"], pids, pairs=False)
print("prompts", len(ids), "ok answers", len(ok), "failed", len(R) - len(ok))
print("DIFFS", bad)
