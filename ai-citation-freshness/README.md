# AI citation freshness: how old are the pages AI engines cite?

**The pages Gemini listed as sources had a median of 62 days since their last update, against 180 days for Google's organic top 10 on the same prompts. Bing Copilot Search showed no such gap: 63 days against 55 for Bing's top 10.** 160 "best X" buyer prompts, three runs per engine.

Source article: [How Old Are the Pages AI Engines Cite? Gemini vs Google, Copilot vs Bing](https://organikpi.com/blog/content-strategy/content-freshness-recency-bias/) (canonical version of this dataset and the full analysis).

## Key numbers

- Gemini's sources were newer than Google's top 10 on 127 of 156 prompts; Copilot Search's were newer than Bing's on 68 of 158 and older on 90
- Median days since first published: Gemini sources 199, Google top 10 764; Copilot Search 251, Bing 302
- "2026" in the page title: 84.5% of Copilot Search sources, 80.3% of Gemini sources, 69.6% of Bing's top 10, 34.6% of Google's
- 32.3% of the pages Copilot Search listed for a prompt were also in Bing's top 10 for it; for Gemini and Google the overlap was 12.2%
- 48 of 103 pages whose modified date matched the fetch day showed the next day's date a day later (generated per request)

## Files

| File | Format | Size |
|---|---|---|
| `organikpi-ai-citation-freshness-2026-12.json` | JSON (with embedded field docs) | 3.6 MB |
| `organikpi-ai-citation-freshness-2026-12.csv` | CSV | 1.1 MB |

6,594 rows: one per page per prompt per engine, for pages listed as sources by Copilot Search or Gemini (set `ai`) and pages in the Bing or Google organic top 10 (set `search`).

## Fields

| Field | Description |
|---|---|
| `query` | the buyer prompt, sent verbatim |
| `segment` | b2b (60 software prompts), con (40 consumer products), dev (30 developer tools), svc (30 business services) |
| `set` | ai = listed as a source in an AI answer; search = in the organic top 10 |
| `engine` | copilot_search or gemini (set ai); bing or google (set search). Pairs: copilot_search with bing, gemini with google |
| `rank` | organic position 1-10 (search only) |
| `runs_listing` | how many of 3 runs listed the page for this prompt (ai only) |
| `page` | host and path, www and tracking parameters removed |
| `capture_date` | day the AI answer or search result was collected |
| `fetched` | true if the page returned HTML when fetched |
| `fetch_date` | day the page was fetched for its dates |
| `published` | published date from machine-readable markup (YYYY-MM-DD), empty if none |
| `modified` | modified date from machine-readable markup, empty if none |
| `date_source` | jsonld, meta or itemprop: where the dates came from |
| `schema_type` | JSON-LD type the dates were read from |
| `title_year` | highest year written in the page title, empty if none |
| `changed_after_capture` | true if a date is later than capture_date, in which case that date is ignored in the age |
| `last_updated_age_days` | capture_date minus the later of published and modified, after dropping dates later than capture_date |
| `modified_regenerates` | true if the modified date equalled the fetch day and showed the next day's date on a second fetch a day later (generated per request); false if it stayed; empty if not checked |

## Method

The 160 prompts are the same "best X" queries as the [ai-citation-rate](../ai-citation-rate/) dataset, so the two join on `query`. AI answers were collected on December 2, 2026 and the US organic top 10 on December 9; every page was fetched on December 9. Dates come only from JSON-LD, meta tags and itemprop attributes, never from visible text. Copilot Search is compared only with Bing and Gemini only with Google. Full methodology in the source article.

## License

CC BY 4.0. Use it freely, credit the [source article](https://organikpi.com/blog/content-strategy/content-freshness-recency-bias/).
