# AI citation rate: domains listed and linked on "best X" prompts

**Bing Copilot Search lists 9.06 domains per answer and links 2.32 of them. Gemini lists 4.67 and links 1.38.** 943 answers to 160 "best X" buyer prompts, each sent three times to each engine.

Source article: [AI Citation Rate: Formula, Benchmarks and Sample Size](https://organikpi.com/blog/geo-ai-search/ai-citation-rate/) (canonical version of this dataset and the full analysis).

## Key numbers

- Share of listed domains that the answer also links: 25.6% on Copilot Search, 29.5% on Gemini
- Tenth most listed domain: 10.8% of Copilot Search answers, 3.7% of Gemini answers
- Tenth most linked domain: 2.9% and 1.5%
- toolradar.com: listed in 113 of 480 Copilot Search answers, linked in none
- 49 domains reached 3% of answers on at least one engine; 26 of them were never listed by the other

## Files

| File | Format | Size |
|---|---|---|
| `organikpi-ai-citation-rate-2026-12.json` | JSON (with embedded field docs) | 1.6 MB |
| `organikpi-ai-citation-rate-2026-12.csv` | CSV | 0.8 MB |

6,628 rows: 6,514 listed domains (one per domain per answer), 97 answers that listed no domains, and 17 failed Gemini requests.

## Fields

| Field | Description |
|---|---|
| `query` | the buyer prompt, sent verbatim |
| `segment` | prompt segment: `b2b` (60 software prompts), `con` (40 consumer products), `dev` (30 developer tools), `svc` (30 business services) |
| `engine` | `copilot_search` (Bing Copilot Search, no country setting) or `gemini` (US) |
| `run` | `1`, `2` or `3`: each prompt was sent three times per engine |
| `status` | `ok`, `no_sources` (the answer listed no domains) or `failed` (no usable answer, excluded from every rate) |
| `domain` | root domain in the answer's source list; google.com is excluded |
| `source_entries` | how many source-list entries the domain has in that answer |
| `pages` | pipe-joined distinct pages listed for the domain, as host, path and any non-tracking query parameters |
| `linked` | `true` if the answer body links to the domain, `false` if not, empty for youtube.com on `copilot_search` because its videos open through Bing video pages |

## Method

The 160 prompts are the same "best X" queries as the [ai-engine-recommendations](../ai-engine-recommendations/) dataset, so the two join on `query`. All answers were collected on December 2, 2026. A citation rate is the number of answers listing (or linking) a domain divided by all usable answers on that engine, including answers with no sources: 480 for Copilot Search and 463 for Gemini. Full methodology in the source article.

## License

CC BY 4.0. Use it freely, credit the [source article](https://organikpi.com/blog/geo-ai-search/ai-citation-rate/).
