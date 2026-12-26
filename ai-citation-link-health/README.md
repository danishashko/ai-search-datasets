# AI citation link health: broken, redirected and off-target links in AI answers

**Of 3,166 URLs that Bing Copilot Search and Gemini cited on 2 December 2026, 0.22% were broken a week later and 1.55% landed on a different page. URLs cited on 24 September by ChatGPT, the Copilot app, Gemini and Google AI Mode were 1.69% broken and 6.09% off target after 76 days.**

Source article: [301 vs 302 vs Canonical for AI Search: What Happens to the Links AI Engines Cite](https://organikpi.com/blog/technical-seo/ai-search-redirects-301-302-canonical/) (canonical version of this dataset and the full analysis).

## Key numbers

- Broken share of cited URLs: Copilot Search 0.23%, Gemini 0.23% (cited 2 Dec); Google AI Mode 0.41%, Gemini 0.92%, ChatGPT 1.4%, Copilot app 3.21% (cited 24 Sep)
- Gemini, same product in both waves: 0.92% broken at 76 days against 0.23% at 7 days (p = 0.03)
- URLs cited in September and again in December: 1 of 509 broken. URLs cited only in September: 69 of 3,631
- 19.3% of cited URLs refuse a plain automated request; a browser-grade US request loads all but 66 of them
- All 359 cited YouTube videos still play; none of the 188 resolved Reddit URLs is gone
- 31 of 47 hard-404 URLs on live hosts have no 200 capture in the Wayback Machine

## Files

| File | Format | Size |
|---|---|---|
| `organikpi-ai-citation-link-health-2026-12.json` | JSON (with embedded field docs) | 7.1 MB |
| `organikpi-ai-citation-link-health-2026-12.csv` | CSV | 3.7 MB |

16,625 rows, one per citation (a URL in an answer's source list, counted once per answer). Google AI Mode links captured only as a site address, with no page, are left out. 2,643 rows are December ChatGPT citations, marked `primary=false`: that collection returned usable answers for 275 of 480 requests and is indicative only.

## Fields

| Field | Description |
|---|---|
| `wave` | `sep` (answers collected 24 Sep 2026) or `dec` (2 Dec 2026) |
| `captured` | date the AI answer was collected |
| `engine` | dec: `copilot_search` (Bing Copilot Search), `gemini`, `chatgpt`; sep: `gemini`, `copilot_app` (Microsoft Copilot app), `ai_mode` (Google AI Mode), `chatgpt` |
| `run` | `1`, `2` or `3`: each prompt was sent three times per engine |
| `query` | the buyer prompt, sent verbatim |
| `segment` | `b2b` (60 software prompts), `con` (40 consumer products), `dev` (30 developer tools), `svc` (30 business services) |
| `cited_url` | the URL in the answer's source list, as cited, without the #fragment |
| `domain` | root domain of `cited_url` |
| `link_class` | see below |
| `final_status` | HTTP status of the last response, empty when no method got an answer |
| `final_url` | where the URL ended after redirects |
| `check_method` | `direct` (plain request), `unlocker` (browser-grade US request), `direct_fallback` (browser-grade request failed, plain result used) or `both_failed` |
| `primary` | `false` for December ChatGPT rows |

### link_class

| Class | Meaning |
|---|---|
| `ok` | loads with a 2xx status, no redirect |
| `redirect_same` | redirects, ends on the same page (protocol, www, subdomain, trailing slash, locale prefix, tracking or added parameters only) |
| `redirect_elsewhere` | redirects to a different page |
| `redirect_homepage` | a deep URL that redirects to a homepage or bare locale root |
| `soft_404` | 200 page titled "not found", "unavailable" and similar, or a redirect to a parent section or error page |
| `not_found` | 404 or 410 (or a YouTube video oEmbed reports missing) |
| `server_error` | 5xx from the site |
| `dead_domain` | host does not resolve (NXDOMAIN on two public resolvers) |
| `blocked_unknown` | no method got a readable answer; never counted as dead |

"Broken" in the article = `redirect_homepage` + `soft_404` + `not_found` + `server_error` + `dead_domain`. "Off target" = broken + `redirect_elsewhere`. Rates use unique URLs per engine and wave, with `blocked_unknown` excluded from the base.

## Method

Same 160 "best X" prompts as the [ai-citation-rate](../ai-citation-rate/) and [ai-engine-recommendations](../ai-engine-recommendations/) datasets; all three join on `query`. Link status as of 9 December 2026. Each URL was requested without following redirects, hops followed to at most 10; blocked, failed and redirecting URLs were re-requested from the US through Bright Data Web Unlocker, whose result decides the class. Pre-registered method and dated amendments are in the source article.

## Reproduce

`verify_dataset.py` recomputes every headline share from the CSV alone (80 values, 0 differences).

## License

CC BY 4.0. Use it freely, credit the [source article](https://organikpi.com/blog/technical-seo/ai-search-redirects-301-302-canonical/).
