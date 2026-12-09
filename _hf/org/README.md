---
title: README
emoji: 🔎
colorFrom: purple
colorTo: pink
sdk: static
pinned: false
---

# OrganiKPI: open data on AI search

OrganiKPI publishes original research on how AI answer engines (ChatGPT, Google AI Mode and AI Overviews, Gemini, Bing Copilot, Perplexity, Claude) choose, cite and recommend sources. Every study ships with its raw data under **CC BY 4.0**, so the numbers can be checked, reused and cited.

- Website and full analyses: [organikpi.com](https://organikpi.com)
- Same datasets on GitHub: [danishashko/ai-search-datasets](https://github.com/danishashko/ai-search-datasets)
- Maintainer: Daniel Shashko

## Datasets

| Dataset | Rows | Analysis |
|---|---:|---|
| [AI citation accuracy: do the cited pages back the claims?](https://huggingface.co/datasets/OrganiKPI/ai-citation-accuracy) | 2,690 | [Article](https://organikpi.com/blog/geo-ai-search/ai-citation-accuracy-study/) |
| [AI citation patterns: 153,425 citations across 6 platforms](https://huggingface.co/datasets/OrganiKPI/ai-citation-patterns) | 153,425 | [Article](https://organikpi.com/blog/seo-strategy/ai-mode-text-fragments-dead-153425-citations/) |
| [AI citation rate: domains listed and linked on "best X" prompts](https://huggingface.co/datasets/OrganiKPI/ai-citation-rate) | 6,628 | [Article](https://organikpi.com/blog/geo-ai-search/ai-citation-rate/) |
| [AI engine brand recommendations on "best X" buyer prompts](https://huggingface.co/datasets/OrganiKPI/ai-engine-recommendations) | 11,889 | [Article](https://organikpi.com/blog/geo-ai-search/ai-engines-different-recommendations/) |
| [The organic squeeze: AI Overviews on 160 commercial queries](https://huggingface.co/datasets/OrganiKPI/ai-mode-organic-squeeze) | 160 | [Article](https://organikpi.com/blog/geo-ai-search/ads-in-google-ai-mode/) |
| [AI Overview citations on "best X" buyer queries](https://huggingface.co/datasets/OrganiKPI/ai-overview-best-x-citations) | 1,208 | [Article](https://organikpi.com/blog/geo-ai-search/ai-overview-citations-best-x-queries/) |
| [ChatGPT and Gemini SaaS price answers](https://huggingface.co/datasets/OrganiKPI/ai-saas-pricing-accuracy) | 10,656 | [Article](https://organikpi.com/blog/geo-ai-search/ai-answers-saas-pricing-wrong/) |
| [ChatGPT citation variance: 4 same-day runs](https://huggingface.co/datasets/OrganiKPI/chatgpt-citation-variance) | 2,642 | [Article](https://organikpi.com/blog/geo-ai-search/chatgpt-citation-variance-study/) |
| [ChatGPT memory vs search brand recommendations](https://huggingface.co/datasets/OrganiKPI/chatgpt-memory-vs-search) | 5,734 | [Article](https://organikpi.com/blog/geo-ai-search/chatgpt-memory-vs-search-brand-recommendations/) |
| [ChatGPT Query Fan-Out (219 queries, August 2026)](https://huggingface.co/datasets/OrganiKPI/chatgpt-query-fanout) | 219 | [Article]() |
| [Grounding citation analysis: 42,971 AI Mode citations decoded](https://huggingface.co/datasets/OrganiKPI/grounding-citation-analysis) | 42,971 | [Article](https://organikpi.com/blog/geo-ai-search/decoded-42971-ai-citations-google-research/) |
| [Which LinkedIn URLs AI engines cite](https://huggingface.co/datasets/OrganiKPI/linkedin-ai-citations) | 4,008 | [Article](https://organikpi.com/blog/geo-ai-search/which-linkedin-urls-ai-engines-cite/) |
| [Query fan-out on the API: 439 searches from five models](https://huggingface.co/datasets/OrganiKPI/query-fanout-api-runs) | 439 | [Article](https://organikpi.com/blog/geo-ai-search/query-fan-out-study/) |
| [Reddit was de-defaulted in ChatGPT, not demoted](https://huggingface.co/datasets/OrganiKPI/reddit-chatgpt-citations) | 10,118 | [Article](https://organikpi.com/blog/geo-ai-search/chatgpt-reddit-citation-collapse/) |
| [Vendor self-ranking lists in AI answers](https://huggingface.co/datasets/OrganiKPI/vendor-self-ranking-lists) | 8,272 | [Article](https://organikpi.com/blog/geo-ai-search/self-promotional-listicles-ai-search/) |

## What the data covers

- **Citations:** which domains and pages AI engines list and link, how often, and how stable that is between runs.
- **Recommendations:** which brands engines name on "best X" buyer prompts, and how that differs across engines.
- **Accuracy:** whether cited pages back the claims, and whether AI answers quote current SaaS prices.
- **Search behaviour:** query fan-out captured from ChatGPT and model APIs, AI Overviews on commercial queries.

## Method standards

Each study fixes its measures in writing before collection, reports null results, records collection dates, and publishes the verification script that recomputes the headline numbers from the released file.

## Using the data

```python
from datasets import load_dataset
ds = load_dataset("OrganiKPI/ai-citation-rate")
```

Cite the source article listed on each dataset page (BibTeX included there). Corrections and questions: open a discussion on the dataset.
