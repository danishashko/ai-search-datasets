# AI bot robots.txt rules vs AI citations: 2,377 domains

**Gemini cited 1 of 58 Google top-10 domains that block Google-Extended in robots.txt (1.7%), against 173 of 866 that leave it open (20.0%).** Copilot Search, which does not read Google-Extended, keeps citing sites that block AI training crawlers.

Source article: [Cloudflare AI Crawl Control: How to Block, Charge, or Allow AI Bots](https://organikpi.com/blog/technical-seo/cloudflare-ai-crawl-control-guide/) (canonical version of this dataset and the full analysis).

## Key numbers

- GPTBot is blocked by 3.5% of 1,469 AI-cited domains and 9.9% of 840 domains that only ranked in Bing or Google
- Google top-10 domains blocking GPTBot and Google-Extended: Gemini cited 1 of 52, Copilot Search 8 of 52
- Google top-10 domains blocking GPTBot only: Gemini cited 5 of 19, Copilot Search 5 of 19
- 43 Copilot-cited domains block GPTBot and hold 330 of 4,351 Copilot Search source entries; forbes.com alone is in 161 of 480 answers
- reddit.com's public robots.txt disallows every crawler; Gemini listed it in 93 of 463 answers

## Files

| File | Format | Size |
|---|---|---|
| `organikpi-ai-bot-robots-2026-12.csv` | CSV, one row per root domain | 0.5 MB |
| `organikpi-ai-bot-robots-2026-12.json` | JSON (same rows, with embedded field docs) | 2.3 MB |
| `organikpi-ai-bot-robots-2026-12-pages.csv` | CSV, one row per AI-cited page | 0.2 MB |
| `verify.py` | recomputes the key numbers from the CSVs | |

2,377 domains (1,487 listed by an AI engine, 890 found only in search) and 3,423 cited pages.

## Fields (domain file)

| Field | Description |
|---|---|
| `domain` | root domain, grouped as in [ai-citation-rate](../ai-citation-rate/); pseudo-roots such as `co.jp` come from that grouping and are marked unreadable |
| `copilot_search_answers` | Copilot Search answers listing the domain as a source (160 prompts x 3 runs, 2 Dec 2026) |
| `gemini_answers` | Gemini answers listing the domain (US, 160 prompts x 3 runs, 2 Dec 2026) |
| `bing_top10_prompts` | prompts (of 160) with the domain in Bing's top 10 organic results, US, 9 Dec 2026 |
| `google_top10_prompts` | the same for Google |
| `robots_status` | `ok` (file read), `none` (no file: 4xx or an HTML page), `unreadable` |
| `robots_url` | final robots.txt URL after redirects |
| `cloudflare_managed` | `1` if the file carries Cloudflare's managed-content block |
| `content_signal` | distinct `Content-Signal` values in the file, pipe-joined |
| `<agent>` | class for each token: `blocked` (`/` disallowed, no Allow exception), `partial` (some path disallowed), `allowed`, `none`, `unreadable` |
| `<agent>_named` | `1` if the file has a group naming the token, `0` if the class comes from `*` or no group |

Agents: `gptbot`, `oai_searchbot`, `chatgpt_user`, `google_extended`, `googlebot`, `bingbot`, `claudebot`, `claude_searchbot`, `perplexitybot`, `ccbot`, `applebot_extended`, `meta_externalagent`, `bytespider`.

## Fields (page file)

| Field | Description |
|---|---|
| `engine` | `gemini` or `copilot_search` |
| `page` | cited page as host, path and non-tracking query |
| `google_extended_allowed`, `googlebot_allowed`, `bingbot_allowed` | `1` allowed, `0` disallowed by the host's robots.txt for that token, `unreadable` if the file could not be read |

## Method

robots.txt was read once per domain and per subdomain on 9 December 2026 and parsed with RFC 9309 rules: exact product-token match, the `*` group when no group names the token, longest matching path wins, Allow wins ties. A `Crawl-delay` line ends a run of `User-agent` lines. The AI answers come from the [ai-citation-rate](../ai-citation-rate/) dataset (2 December 2026) and join on `domain`. robots.txt states a preference and can differ by requester or location, and the files were read a week after the answers. Full methodology in the source article.

## Verify

```
python verify.py
```

Expected output ends with `differences: 0`.

## License

CC BY 4.0. Credit "OrganiKPI, organikpi-ai-bot-robots-2026-12" with a link to the source article.
