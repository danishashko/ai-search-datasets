# AI citation patterns: 153,425 citations across 6 platforms

**153,425 citations from 5,000 queries across six AI platforms (May 2026), with the text fragment that marks the cited passage decoded wherever the platform exposed one.**

Source article: [Google Killed Text Fragments in AI Mode. Here Is What 153,425 Citations Say to Do About It](https://organikpi.com/blog/seo-strategy/ai-mode-text-fragments-dead-153425-citations/) (canonical version of this dataset and the full analysis).

## Key numbers

- Google AI Mode 88,392 citations, Grok 30,676, Gemini 13,487, Copilot 8,779, Perplexity 8,562, ChatGPT 3,529
- Google AI Mode dropped text fragment exposure from 70.9% (March 2026) to 0%
- Gemini exposed fragments on 84.1% of its citations: 11,346 decoded fragments in this file. Most hold only the first and last few words of the cited passage
- ChatGPT cited URLs overlap Google top-10 organic at just 4.2%
- 44,245 rows are flagged as cited inline in the answer text; the rest are returned as sources

## Files

| File | What it holds |
|---|---|
| `citations.csv.gz` | 153,425 rows, one per citation: platform, query, URL, domain, decoded text fragment (where present), position data |
| `answers.csv` | one row per query/platform answer: word count, sentence count, list/table flags, citation count |

## Main fields (citations.csv)

| Field | Description |
|---|---|
| `platform` | `ai_mode`, `grok`, `gemini`, `copilot`, `perplexity`, or `chatgpt` |
| `query` | the query sent to the platform |
| `citation_url_clean` | cited URL with the text fragment stripped |
| `domain` | site of the cited URL, without `www.` (subdomains are kept) |
| `cited_flag` | true if the URL is cited inline in the answer text (not just listed as a source) |
| `has_text_fragment` | true if the citation URL carried a `#:~:text=` fragment |
| `cited_sentence` / `cited_passage` | the decoded start marker, and the start and end markers together, where a fragment existed. The full passage is the text between the two markers on the source page |
| `cited_sentence_word_count` | words in the start and end markers together. This is not the length of the cited passage. Measured on the source pages, the median Gemini passage is 43 words (10,179 passages) |

Full pipeline, notebooks, and charts live in the original study repo: [danishashko/ai-citation-patterns](https://github.com/danishashko/ai-citation-patterns).

## License

CC BY 4.0. Use it freely, credit the [source article](https://organikpi.com/blog/seo-strategy/ai-mode-text-fragments-dead-153425-citations/).
