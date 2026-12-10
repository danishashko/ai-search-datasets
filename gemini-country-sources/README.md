# Gemini by country: same English prompt, four countries

**Two Gemini answers from the same country share 20.2% of their cited domains. Answers from different countries share 11.6%.** 1,120 answers to 140 English "best X" buyer prompts, sent from the US, the UK, Germany and Israel, two runs each.

Source article: [Multilingual GEO: Gemini Cites Different Sources by Country](https://organikpi.com/blog/geo-ai-search/multilingual-geo-international-ai-search/) (canonical version of this dataset and the full analysis).

## Key numbers

- Source overlap: 20.2% within a country, 11.6% across countries, a gap of 8.6 points (95% interval 6.6 to 10.7); all six country pairs show a gap
- Brand overlap: 45.0% within a country, 39.7% across countries, a gap of 5.3 points; smallest for US vs Israel (2.2), largest for US vs Germany (8.1)
- Answers citing a local ccTLD domain: 16.1% in the UK (.uk), 11.4% in Germany (.de), 1.8% in Israel (.il), none of these in the US
- Answers mentioning the local currency: GBP 19.3% (UK), EUR 13.2% (Germany), ILS 1.1% (Israel); 63.2% of Israeli answers mention USD

## Files

| File | Format | Size |
|---|---|---|
| `organikpi-gemini-country-sources-2026-12.json` | JSON (with embedded field docs) | 0.6 MB |
| `organikpi-gemini-country-sources-2026-12.csv` | CSV | 0.3 MB |

1,120 rows, one per answer (140 prompts x 4 countries x 2 runs). No failed requests.

## Fields

| Field | Description |
|---|---|
| `prompt_index` | 0-based line of the prompt in the 160-prompt list; prompts with index % 8 == 7 were left out by rule before collection |
| `query` | the English buyer prompt, sent verbatim with no location words |
| `segment` | `b2b` (software), `con` (consumer products), `dev` (developer tools), `svc` (business services) |
| `country` | country set on the request: `US`, `GB`, `DE` or `IL` |
| `run` | `1` or `2`: each prompt was sent twice per country, all eight cells at the same time |
| `status` | `ok`, or `failed` (excluded from every measure; none in this release) |
| `date` | UTC date the answer was captured |
| `interface_label` | the model label Gemini showed, which follows the interface language of the location |
| `domains` | pipe-joined root domains in the answer's source list, once each; google.com excluded |
| `brand_keys` | pipe-joined brand keys: first word of each product or company name found in bold text or the first column of a table |
| `brand_names` | pipe-joined cleaned names behind the brand keys, lowercased |
| `currencies` | currencies mentioned: `USD`, `GBP`, `EUR`, `ILS` |
| `countries_named` | countries named in the answer: `US`, `GB`, `DE`, `IL` |
| `language` | `en`, `de` or `he` |
| `words` | answer length in words |

## Method

The 140 prompts are the 160 "best X" queries of the [ai-citation-rate](../ai-citation-rate/) and [ai-engine-recommendations](../ai-engine-recommendations/) datasets minus every eighth one, so they join on `query`. All answers were collected on December 9, 2026 through the Gemini web app with the request's country set per arm. Overlap is the Jaccard index per prompt: same-country = run 1 against run 2, across countries = the mean of the four cross-run pairings. Brand extraction is rule-based (bold spans and first table column, a fixed stop list, first word as key); a hand check of 40 random entries found 38 real brands, so `brand_keys` holds some generic labels. The collector sets a location, not a signed-in user. Full methodology in the source article.

## Reproduce

`verify_dataset.py` recomputes every headline number from the CSV alone (0 differences against the analysis output).

## License

CC BY 4.0. Use it freely, credit the [source article](https://organikpi.com/blog/geo-ai-search/multilingual-geo-international-ai-search/).
