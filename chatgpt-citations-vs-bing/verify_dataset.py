"""Recompute the headline numbers from the public CSV only and compare with the article."""

import csv
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).parent
rows = list(csv.DictReader(open(HERE / "chatgpt-citations-vs-bing-2026-12.csv", encoding="utf-8")))
n = len(rows)
bad = 0


def chk(name, got, want):
    global bad
    ok = got == want
    bad += not ok
    print("OK  " if ok else "DIFF", name, got, want)


def share(rs, f):
    return round(100 * sum(map(f, rs)) / len(rs), 1)


def on(*cols):
    return lambda r: any(r[c] == "1" for c in cols)


def off(*cols):
    return lambda r: not on(*cols)(r)


B, G = "bing_top20_same_url", "google_top20_same_url"
BD, GD = "bing_top20_same_domain", "google_top20_same_domain"

chk("rows", n, 4835)
chk("prompts", len({r["prompt"] for r in rows}), 310)
chk("answers", len({(r["prompt"], r["run"]) for r in rows}), 878)
chk("Bing top 10, same URL", share(rows, on("bing_top10_same_url")), 8.3)
chk("Bing top 20, same URL", share(rows, on(B)), 10.2)
chk("Google top 10, same URL", share(rows, on("google_top10_same_url")), 3.6)
chk("Google top 20, same URL", share(rows, on(G)), 4.9)
chk("either top 20", share(rows, on(B, G)), 13.1)
chk("neither top 20", share(rows, off(B, G)), 86.9)
chk("Bing top 20, same domain", share(rows, on(BD)), 19.3)
chk("Google top 20, same domain", share(rows, on(GD)), 14.3)
chk("neither, same domain", share(rows, off(BD, GD)), 72.6)

flagged = [r for r in rows if r["collector_search_flag"] == "1"]
chk("flagged-as-searched, Bing top 20", share(flagged, on(B)), 13.5)
chk("flagged-as-searched, Google top 20", share(flagged, on(G)), 6.0)

for t, b, g in (
    ("buyer", 7.1, 3.4),
    ("informational", 18.3, 12.8),
    ("news", 12.8, 4.1),
    ("local", 36.4, 9.3),
    ("health_money", 11.4, 8.9),
):
    rs = [r for r in rows if r["question_type"] == t]
    chk(f"{t}, Bing top 20", share(rs, on(B)), b)
    chk(f"{t}, Google top 20", share(rs, on(G)), g)

deep = [r for r in rows if urlsplit(r["cited_url"]).path not in ("", "/")]
chk("homepages", n - len(deep), 1490)
chk("without homepages, Bing top 20", share(deep, on(B)), 14.3)



def key(r):
    u = urlsplit(r["cited_url"].lower())
    return r["prompt"], u.netloc.removeprefix("www."), u.path.rstrip("/")


once = list({key(r): r for r in rows}.values())
chk("once per prompt", len(once), 2668)
chk("once per prompt, Bing top 20", share(once, on(B)), 8.9)
print("differences:", bad)
