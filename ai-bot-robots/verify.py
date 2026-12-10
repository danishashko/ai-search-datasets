"""Recompute the headline numbers of organikpi-ai-bot-robots-2026-12 from the two CSVs in this folder. Prints each check and the number of differences (expected: 0)."""
import csv,sys
from pathlib import Path
H=Path(__file__).parent; N="organikpi-ai-bot-robots-2026-12"
R=list(csv.DictReader(open(H/f"{N}.csv",encoding="utf-8"))); P=list(csv.DictReader(open(H/f"{N}-pages.csv",encoding="utf-8")))
i=int; OPEN=("partial","allowed"); pct=lambda k,n: round(100*k/n,1)
cited=[r for r in R if i(r["copilot_search_answers"]) or i(r["gemini_answers"])]; sonly=[r for r in R if r not in cited]
def share(S,col):
    b=sum(r[col]=="blocked" for r in S); n=sum(r[col] in ("blocked",)+OPEN for r in S); return pct(b,n)
gtop=[r for r in R if i(r["google_top10_prompts"])]; btop=[r for r in R if i(r["bing_top10_prompts"])]
def rate(T,col,eng,cls):
    L=[r for r in T if (r[col]=="blocked") == (cls=="blocked") and r[col] in ("blocked",)+OPEN]
    return [sum(i(r[eng])>0 for r in L),len(L)]
both=[r for r in gtop if r["gptbot"]=="blocked" and r["google_extended"]=="blocked"]
gonly=[r for r in gtop if r["gptbot"]=="blocked" and r["google_extended"] in OPEN]
cop=[r for r in R if i(r["copilot_search_answers"])]
g_pages=[p for p in P if p["engine"]=="gemini" and p["google_extended_allowed"] in("0","1")]
CHECK={
"domains (AI-cited, search-only)":([len(cited),len(sonly)],[1487,890]),
"readable robots.txt (AI-cited, search-only)":([sum(r["robots_status"]=="ok" for r in cited),sum(r["robots_status"]=="ok" for r in sonly)],[1469,840]),
"GPTBot blocked % (AI-cited, search-only)":([share(cited,"gptbot"),share(sonly,"gptbot")],[3.5,9.9]),
"ClaudeBot blocked %":([share(cited,"claudebot"),share(sonly,"claudebot")],[3.3,10.1]),
"Google-Extended blocked %":([share(cited,"google_extended"),share(sonly,"google_extended")],[2.5,8.7]),
"CCBot blocked %":([share(cited,"ccbot"),share(sonly,"ccbot")],[5.4,11.9]),
"Google top 10, Gemini-cited: Google-Extended blocked":(rate(gtop,"google_extended","gemini_answers","blocked"),[1,58]),
"Google top 10, Gemini-cited: Google-Extended open":(rate(gtop,"google_extended","gemini_answers","open"),[173,866]),
"Google top 10, blocks GPTBot and Google-Extended: Gemini, Copilot":([sum(i(r["gemini_answers"])>0 for r in both),sum(i(r["copilot_search_answers"])>0 for r in both),len(both)],[1,8,52]),
"Google top 10, blocks GPTBot only: Gemini, Copilot":([sum(i(r["gemini_answers"])>0 for r in gonly),sum(i(r["copilot_search_answers"])>0 for r in gonly),len(gonly)],[5,5,19]),
"Copilot-cited domains blocking GPTBot, their answer entries, all entries":([sum(r["gptbot"]=="blocked" for r in cop),sum(i(r["copilot_search_answers"]) for r in cop if r["gptbot"]=="blocked"),sum(i(r["copilot_search_answers"]) for r in R)],[43,330,4351]),
"Copilot-cited domains blocking Bingbot":([sum(r["bingbot"]=="blocked" for r in cop)],[1]),
"Bing top 10, Copilot-cited: GPTBot blocked / open":([rate(btop,"gptbot","copilot_search_answers","blocked"),rate(btop,"gptbot","copilot_search_answers","open")],[[19,48],[362,560]]),
"Gemini-cited pages disallowed for Google-Extended":([sum(p["google_extended_allowed"]=="0" for p in g_pages),len(g_pages)],[70,1279]),
"forbes.com Copilot answers, reddit.com Gemini answers":([next(i(r["copilot_search_answers"]) for r in R if r["domain"]=="forbes.com"),next(i(r["gemini_answers"]) for r in R if r["domain"]=="reddit.com")],[161,93]),
}
d=0
for k,(got,exp) in CHECK.items():
    ok=got==exp; d+=not ok; print(f"{'OK ' if ok else 'DIFF'} {k}: {got}" + ("" if ok else f" expected {exp}"))
print("differences:",d); sys.exit(1 if d else 0)
