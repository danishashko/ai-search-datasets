"""Recompute headline figures from the public CSV only and compare with results.json."""
import csv,json,statistics as st
from collections import defaultdict
R=json.load(open("results.json"))
rows=list(csv.DictReader(open("organikpi-ai-citation-freshness-2026-12.csv",encoding="utf-8")))
PAIR={"copilot_search":"bing","gemini":"google"}
bad=0
def chk(name,a,b):
    global bad
    ok=(a==b) or (isinstance(a,(int,float)) and isinstance(b,(int,float)) and abs(a-b)<1e-9)
    if not ok: bad+=1
    print(("OK  " if ok else "DIFF"),name,a,b)
for eng,se in PAIR.items():
    ages=defaultdict(lambda: defaultdict(list)); uni={"ai":{},"search":{}}
    for r in rows:
        if r["engine"] in (eng,se) and r["last_updated_age_days"]!="":
            ages[r["set"]][r["query"]].append(int(r["last_updated_age_days"]))
            uni[r["set"]].setdefault(r["page"],int(r["last_updated_age_days"]))
    d=[st.median(ages["ai"][q])-st.median(ages["search"][q]) for q in ages["ai"] if q in ages["search"]]
    p=R[eng]["paired"]
    chk(f"{eng} prompts",len(d),p["prompts"]); chk(f"{eng} median diff",st.median(d),p["median_diff_days"])
    chk(f"{eng} ai newer",sum(x<0 for x in d),p["ai_newer"]); chk(f"{eng} ai older",sum(x>0 for x in d),p["ai_older"])
    chk(f"{eng} AI median",st.median(uni["ai"].values()),R[eng]["ai"]["median_upd"])
    chk(f"{eng} search median",st.median(uni["search"].values()),R[eng]["search"]["median_upd"])
print("differences:",bad)
