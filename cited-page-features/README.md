# Cited page features: what AI-cited pages have that skipped top-10 pages lack

**On the same prompt, Gemini-cited pages carry Article schema 32.5 points more often and FAQPage schema 23.4 points more often than the Google top-10 pages Gemini does not cite. HowTo schema is on 0.2% of Gemini-cited pages and 1.7% of Copilot Search-cited pages.** 4,665 usable pages, 160 "best X" buyer prompts, December 2026.

Source article: [FAQ vs HowTo vs Article Schema: What 4,665 Pages Show About AI Citations](https://organikpi.com/blog/technical-seo/faq-howto-article-schema-ai-citations/) (canonical version of this dataset and the full analysis).

## Key numbers

Mean same-prompt gap, cited minus skipped, in percentage points (95% bootstrap interval):

| Signal | Gemini vs Google | Copilot Search vs Bing |
|---|---|---|
| Article schema | +32.5 (27.7 to 37.4) | +12.2 (6.5 to 18.3) |
| FAQPage schema | +23.4 (18.9 to 27.9) | +6.2 (0.3 to 12.1), not clear after Holm |
| HowTo schema | -0.9 (-1.9 to -0.1), not clear after Holm | +0.6 (-0.3 to 1.5) |
| 2026 or later in the title | +55.6 (51.1 to 59.9) | +27.9 (21.4 to 34.7) |
| Has a table | +35.1 (30.8 to 39.3) | +22.9 (17.0 to 28.5) |
| Microdata present | -8.0 (-11.6 to -4.3), +0.1 without near-empty pages | +0.4 (-4.4 to 5.2) |

- A Gemini-cited page has more main-content words than a skipped Google page in 74% of same-prompt pairs (62% on Copilot Search).
- Comparing listicles with listicles only, Article (+19.5) and FAQPage (+16.7) stay clear on Gemini; neither stays clear on Copilot Search.
- 32% of Copilot Search's cited prompt-pages are in the Bing top 10 for that prompt; 11% of Gemini's are in the Google top 10.

## Files

| File | Format | Size |
|---|---|---|
| `organikpi-cited-page-features-2026-12.csv` | CSV | 1.7 MB |
| `organikpi-cited-page-features-2026-12.json` | JSON (with embedded field docs) | 4.4 MB |
| `results.json` | every measure in the pre-registered method, both pairs | 0.2 MB |
| `verify_dataset.py` | recomputes the headline gaps from the CSV and compares with `results.json` | 4 KB |

5,283 rows: one per engine pair, prompt and page. A page appears once per prompt it belongs to, on each pair. 4,752 unique pages; 4,665 usable (fetched, not an error page).

## Fields

| Field | Description |
|---|---|
| `pair` | `copilot_search_vs_bing` or `gemini_vs_google`; engines are never cross-paired |
| `query` | the buyer prompt, sent verbatim to the AI engine and the search engine |
| `segment` | `b2b` (60 software prompts), `con` (40 consumer products), `dev` (30 developer tools), `svc` (30 business services) |
| `page` | normalised page: host without www, path without trailing slash, non-tracking query parameters |
| `group` | `cited_only`, `cited_ranked` (cited and in that prompt's top 10) or `ranked_only` (in the top 10, not cited) |
| `rank` | position in the paired search engine's top 10 for this prompt, empty if not in it |
| `usable` | `1` if fetched and not an error page; feature columns are empty when `0` |
| `page_type` | first matching rule: video, forum, homepage, docs, listicle, review, product, other |
| `lang` | primary subtag of `<html lang>`, or `unknown` |
| `words` | word count of the main content (trafilatura extraction) |
| `h2`, `h3`, `tables`, `ol`, `ul`, `images` | counts in the main content |
| `outbound_links` | distinct main-content links to another registrable domain |
| `ld_any` | parseable JSON-LD present |
| `ld_article` | Article family: Article, BlogPosting, NewsArticle, TechArticle, Report, ScholarlyArticle and news subtypes |
| `ld_faqpage`, `ld_howto`, `ld_itemlist`, `ld_breadcrumb` | FAQPage, HowTo, ItemList, BreadcrumbList in JSON-LD |
| `ld_product` | Product or ProductGroup |
| `ld_review` | Review or a Review subtype (AggregateRating alone does not count) |
| `ld_organization` | Organization or a common subtype |
| `ld_person` | a Person node anywhere in JSON-LD |
| `microdata_any` | the HTML has an `itemscope` attribute |
| `byline` | meta author, rel=author, itemprop=author, or an author/byline element with 2-120 characters |
| `author_signal` | `byline` or `ld_person` |
| `visible_date` | a day-month-year date in the visible body text, or a non-empty `<time>` element |
| `title_year`, `title_year_current` | any year, or 2026 or later, in `<title>` |
| `ld_types` | every schema.org type found in JSON-LD, lowercased, pipe-joined |
| `title` | the page's `<title>` |

## Method

Cited pages are every page Bing Copilot Search and Gemini listed as a source across three runs of each prompt on December 2, 2026 (the [ai-citation-rate](../ai-citation-rate/) dataset, joinable on `query`). Skipped pages are the Bing or Google top 10 (US, English) for the same prompt on December 9, 2026, minus pages the paired AI engine cited. Every page was fetched once as served HTML, without JavaScript rendering, on December 9, 2026.

Binary signals: per prompt, share among cited pages minus share among skipped pages, averaged over prompts with at least one usable page on each side (157 for Gemini, 150 for Copilot Search). Count signals: per prompt, the probability that a cited page exceeds a skipped page (ties count half), averaged over prompts. 95% intervals bootstrap prompts (10,000 resamples, seed 20261209). A gap is called clear only if its interval excludes zero and its Wilcoxon signed-rank p-value survives a Holm correction across the 37 signals within each pair. The method was written before collection. These are correlations; no causal claim is made.

```
python verify_dataset.py   # 0 differences against results.json
```

## License

CC BY 4.0. Use it freely, credit the [source article](https://organikpi.com/blog/technical-seo/faq-howto-article-schema-ai-citations/).
