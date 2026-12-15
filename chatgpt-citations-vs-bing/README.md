# ChatGPT citations vs Bing and Google top 20

**10.2% of the URLs ChatGPT cited were in Bing's top 20 for the same prompt. 4.9% were in Google's, and 86.9% were in neither.** 4,835 cited URLs from 878 answers, checked against both engines' results for the exact prompt.

Source article: [Only 10% of ChatGPT Citations Rank in Bing's Top 20 for the Prompt](https://organikpi.com/blog/geo-ai-search/chatgpt-citations-bing-overlap-study/) (canonical version of this dataset and the full analysis).

## Key numbers

- Same URL in the top 10: Bing 8.3%, Google 3.6%
- Same URL in either engine's top 20: 13.1%
- Same site in the top 20: Bing 19.3%, Google 14.3%, neither 72.6%
- Bing top 20 by question type: local 36.4%, informational 18.3%, news 12.8%, health and money 11.4%, buyer 7.1%
- 1,490 cited URLs are homepages, nearly all on buyer prompts. Without them, Bing's top 20 holds 14.3%

## Files

| File | Format | Size |
|---|---|---|
| `chatgpt-citations-vs-bing-2026-12.json` | JSON | 2.1 MB |
| `chatgpt-citations-vs-bing-2026-12.csv` | CSV | 0.6 MB |

4,835 rows, one per cited URL per answer. One of the study's 4,836 cited URLs is left out of the file; every share above is the same with or without it.

## Fields

| Field | Description |
|---|---|
| `prompt` | the question, sent verbatim to ChatGPT, Bing and Google |
| `question_type` | `buyer` ("best X"), `informational`, `news`, `local` or `health_money` |
| `run` | `1`, `2` or `3`: each prompt ran three times |
| `cited_url` | the URL ChatGPT cited, with query parameters and fragment removed |
| `cited_domain` | registered domain of the cited URL |
| `bing_top10_same_url` / `bing_top20_same_url` | `1` if the same URL is in Bing's top 10 / top 20 for the prompt |
| `bing_position` | best position of that URL in Bing's top 20, empty if absent |
| `bing_top20_same_domain` | `1` if any page from the same registered domain is in Bing's top 20 |
| `google_top10_same_url` / `google_top20_same_url` | the same for Google |
| `google_position` | best position of that URL in Google's top 20, empty if absent |
| `google_top20_same_domain` | the same for Google |
| `collector_search_flag` | `1` if the collection flagged the answer as having searched the web. The flag missed 393 answers that carry citations, so do not use it as a search rate |

## Method

317 prompts ran three times each on chatgpt.com, US, on December 14, 2026. 310 of them drew cited URLs and appear here. Bing's and Google's top 20 organic results for each exact prompt were collected the same day, US, English, through Bright Data's collectors, as were the ChatGPT answers. Links on product cards are excluded. URLs match when host and path are identical after lowercasing and removing www, a trailing slash and all URL parameters.

ChatGPT writes its own search queries, and the collection did not expose them. A cited page can rank for a search that is not in this data, so the match rate does not show which search engine ChatGPT uses. Many cited homepages are links placed beside a recommended product. Full methodology in the source article.

## Reproduce

`verify_dataset.py` recomputes the numbers above from the CSV alone (0 differences against the article).

## License

CC BY 4.0. Use it freely, credit the [source article](https://organikpi.com/blog/geo-ai-search/chatgpt-citations-bing-overlap-study/).
