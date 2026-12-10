# llms.txt adoption and AI citations

**56.6% of domains cited by Bing Copilot Search or Gemini serve a valid llms.txt, against 34.3% of domains that rank in the Bing or Google top 10 for the same prompts without being cited, and 20.8% of the Tranco top 1,000.** 12,044 domains checked for /llms.txt and /llms-full.txt in December 2026.

Source article: [llms.txt in 2026: What the Adoption Data Shows and When It Is Worth Implementing](https://organikpi.com/blog/distribution/llms-txt-adoption-impact/) (canonical version of this dataset and the full analysis).

## Key numbers

- Valid llms.txt: 56.6% of 1,447 AI-cited domains, 34.3% of 793 ranked but uncited domains, 20.8% of 649 Tranco top 1,000 domains, 16.0% of 7,232 Tranco top 10,000 domains (domains that answered)
- Among 1,335 ranking domains: 51.7% of those with llms.txt were cited, 32.5% without; Mantel-Haenszel odds ratio 2.37 (1.89 to 2.96) stratified by prompt segment and Tranco tier
- Same prompt, Copilot Search vs Bing top 10: odds ratio 3.10 (2.27 to 4.24). Gemini vs Google top 10: 1.20 (0.86 to 1.69), no detectable association
- Among cited domains, median answers listing the domain is the same with and without the file (3 on Copilot Search, 2 on Gemini)
- 14.6% of the Tranco top 1,000 that answered return an HTML page with status 200 at /llms.txt
- 69 invalid files are Rank Math output with a plain line above the H1

## Files

| File | Format | Rows |
|---|---|---|
| `organikpi-llms-txt-adoption-2026-12-domains.csv` / `.json` | one row per domain | 12,044 |
| `organikpi-llms-txt-adoption-2026-12-prompt-pairs.csv` / `.json` | one row per prompt, search engine and top 10 domain | 2,759 |

The JSON files embed the field definitions.

## Fields: domains

| Field | Description |
|---|---|
| `domain` | root domain (last two labels, three for co.uk-style suffixes) |
| `set_cited` | 1 if Bing Copilot Search or Gemini listed the domain as a source in the 2 Dec 2026 wave of [ai-citation-rate](../ai-citation-rate/) |
| `set_ranked` | 1 if the domain is in the Bing or Google top 10 organic results for at least one of the same 160 prompts (9 Dec 2026) |
| `tranco_rank` | rank in Tranco list GQ5JK, empty if unranked |
| `set_tranco_top10k` | 1 if `tranco_rank` is 10,000 or better |
| `segments_ranked` / `segments_cited` | pipe-joined prompt segments (b2b, con, dev, svc) where the domain ranks / is cited |
| `copilot_answers` / `gemini_answers` | answers (of 480 per engine) listing the domain |
| `llms_status` | `valid`, `invalid`, `absent`, `blocked` or `unreachable` for /llms.txt, best of the bare domain and www |
| `llms_http_status`, `llms_content_type`, `llms_final_url` | of the response that decided the status (final URL is the requested URL for Unlocker fetches) |
| `llms_bytes` | file size, valid and invalid files only |
| `llms_fetched_via` | `direct`, or `unlocker` for a retry after a block |
| `llms_links`, `llms_sections`, `llms_summary` | Markdown links, H2 sections, and 1 if a blockquote follows the H1, valid files only |
| `llms_full_status` | the same classification for /llms-full.txt |

## Fields: prompt pairs

`query`, `segment`, `search_engine` (bing or google), `ai_engine` (copilot_search paired with bing, gemini with google), `domain` (in that engine's top 10), `cited` (1 if the paired AI engine listed it in any usable run of the prompt), `llms_status`.

## Method

- **valid:** status 200 at a path ending in /llms.txt after redirects, non-empty, not HTML, first non-empty line a Markdown H1 that is not an error title.
- **invalid:** status 200 text at the llms.txt path without an H1 first.
- **absent:** 404, 410 or other 4xx, an HTML page with status 200, an empty body, or a redirect away from the llms.txt path.
- **blocked:** 401, 403, 429 or a challenge page, after one retry through Bright Data Web Unlocker. **unreachable:** DNS, TLS, timeout or 5xx on both hosts.
- Adoption = valid / (valid + invalid + absent). Files fetched 9 and 10 December 2026; AI answers are from 2 December 2026. Pre-registered method, amendments and the spot check are in the source article's method section.

## License

CC BY 4.0. Use it freely, credit the [source article](https://organikpi.com/blog/distribution/llms-txt-adoption-impact/).
