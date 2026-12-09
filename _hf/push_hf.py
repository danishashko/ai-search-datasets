"""Mirror every dataset folder in this repo to huggingface.co/datasets/OrganiKPI/<folder>.
Builds a HF dataset card (YAML metadata + the GitHub README + load/cite sections). CSVs drive the viewer.
Usage: python _hf/push_hf.py [--dry] [--card-only] [folder ...]"""

import csv
import gzip
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORG = "OrganiKPI"
GH = "https://github.com/danishashko/ai-search-datasets/tree/main"
SKIP = {"HANDOFF.md"}
NL = "\n"
KW = (
    ("chatgpt", "chatgpt"),
    ("gemini", "gemini"),
    ("perplexity", "perplexity"),
    ("copilot", "bing-copilot"),
    ("ai mode", "google-ai-mode"),
    ("ai overview", "ai-overviews"),
    ("claude", "claude"),
    ("reddit", "reddit"),
    ("linkedin", "linkedin"),
    ("fan-out", "query-fan-out"),
    ("pric", "pricing"),
    ("brand", "brand-visibility"),
    ("serp", "serp"),
    ("youtube", "youtube"),
    ("grok", "grok"),
)


def rows(p):
    op = gzip.open if p.suffix == ".gz" else open
    with op(p, "rt", encoding="utf-8", newline="") as f:
        return sum(1 for _ in csv.reader(f)) - 1


def size_cat(n):
    for lim, lab in (
        (1e3, "n<1K"),
        (1e4, "1K<n<10K"),
        (1e5, "10K<n<100K"),
        (1e6, "100K<n<1M"),
    ):
        if n < lim:
            return lab
    return "1M<n<10M"


def live_title(url):
    """Current post title from the WordPress REST API, so citations match the live article."""
    import html

    import requests

    slug = url.rstrip("/").rsplit("/", 1)[-1]
    try:
        r = requests.get(
            "https://organikpi.com/wp-json/wp/v2/posts",
            params={"slug": slug, "_fields": "title"},
            timeout=30,
        ).json()
        return html.unescape(r[0]["title"]["rendered"]) if r else None
    except Exception:
        return None


def cfg_name(p, i):
    return (
        "default"
        if i == 0
        else re.sub(r"[^a-z0-9]+", "_", p.name.split(".")[0].lower())
    )


def card(d):
    body = (d / "README.md").read_text(encoding="utf-8")
    title = body.splitlines()[0].lstrip("# ").strip()
    body = re.sub(
        r"\]\(\.\./([\w-]+)/?\)",
        lambda m: f"](https://huggingface.co/datasets/{ORG}/{m.group(1)})",
        body,
    )
    csvs = sorted(p for p in d.iterdir() if p.name.endswith((".csv", ".csv.gz")))
    n = max(rows(p) for p in csvs)
    low = body.lower()
    tags = [
        "ai-search",
        "generative-engine-optimization",
        "answer-engine-optimization",
        "llm-citations",
        "seo",
        "organikpi",
    ]
    tags += [t for k, t in KW if k in low and t not in tags]
    cfg = NL.join(
        f'- config_name: {cfg_name(p, i)}{NL}  data_files: "{p.name}"'
        for i, p in enumerate(csvs)
    )
    head = NL.join(
        [
            "---",
            "license: cc-by-4.0",
            "language:",
            "- en",
            f'pretty_name: "{title.replace(chr(34), chr(39))}"',
            "size_categories:",
            f"- {size_cat(n)}",
            "task_categories:",
            "- question-answering",
            "- text-retrieval",
            "multilinguality:",
            "- monolingual",
            "source_datasets:",
            "- original",
            "annotations_creators:",
            "- machine-generated",
            "language_creators:",
            "- machine-generated",
            "- expert-generated",
            "tags:",
            *[f"- {t}" for t in tags],
            "configs:",
            cfg,
            "---",
            "",
        ]
    )
    lines = body.splitlines()
    lines.insert(
        1,
        f"{NL}Also on GitHub: [{d.name}]({GH}/{d.name}). Published by [OrganiKPI](https://organikpi.com), an independent research site on AI search.",
    )
    art = re.search(r"\[([^\]]+)\]\((https://organikpi\.com/[^)\s]+)\)", body)
    atitle, aurl = (
        (art.group(1), art.group(2)) if art else (title, "https://organikpi.com")
    )
    atitle = live_title(aurl) or atitle
    m = re.search(r"20\d\d-(\d\d)", ",".join(p.name for p in d.iterdir()))
    year, month = "2026", (m.group(1) if m else None)
    key = "organikpi2026" + re.sub(r"[^a-z]", "", d.name)[:24]
    load = NL.join(
        f'ds = load_dataset("{ORG}/{d.name}"'
        + ("" if i == 0 else f', "{cfg_name(p, i)}"')
        + ")"
        for i, p in enumerate(csvs)
    )
    bib = [
        f"@misc{{{key},",
        f"  title     = {{{atitle}}},",
        "  author    = {Shashko, Daniel},",
        "  publisher = {OrganiKPI},",
        f"  year      = {{{year}}},",
    ]
    if month:
        bib.append(f"  month     = {{{month}}},")
    bib += [
        f"  url       = {{{aurl}}},",
        f"  note      = {{Dataset: https://huggingface.co/datasets/{ORG}/{d.name}}}",
        "}",
    ]
    extra = NL.join(
        [
            "",
            "## Load it",
            "",
            "```python",
            "from datasets import load_dataset",
            load,
            "```",
            "",
            f'Or with pandas: `pd.read_csv("hf://datasets/{ORG}/{d.name}/{csvs[0].name}")`.',
            "",
            "## Citation",
            "",
            "If you use this dataset, cite the source article:",
            "",
            "```bibtex",
            *bib,
            "```",
            "",
            f"Plain text: Shashko, D. ({year}). *{atitle}*. OrganiKPI. {aurl}",
            "",
            "## More AI search datasets",
            "",
            f"All OrganiKPI datasets: [huggingface.co/{ORG}](https://huggingface.co/{ORG}) and [GitHub](https://github.com/danishashko/ai-search-datasets). Questions or corrections: open a discussion on this dataset page.",
            "",
        ]
    )
    return head + NL.join(lines).rstrip() + NL + extra


def main():
    dry = "--dry" in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    dirs = [
        d
        for d in sorted(ROOT.iterdir())
        if d.is_dir()
        and (d / "README.md").exists()
        and not d.name.startswith((".", "_"))
    ]
    if only:
        dirs = [d for d in dirs if d.name in only]
    if not dry:
        from huggingface_hub import HfApi

        api = HfApi()
    for d in dirs:
        c = card(d)
        if dry:
            print("=" * 10, d.name)
            print(c)
            continue
        rid = f"{ORG}/{d.name}"
        api.create_repo(rid, repo_type="dataset", exist_ok=True)
        api.upload_file(
            path_or_fileobj=c.encode("utf-8"),
            path_in_repo="README.md",
            repo_id=rid,
            repo_type="dataset",
            commit_message="Dataset card",
        )
        if "--card-only" in sys.argv:
            print("card", rid)
            continue
        api.upload_folder(
            folder_path=str(d),
            repo_id=rid,
            repo_type="dataset",
            ignore_patterns=["README.md", *SKIP],
            commit_message="Data files",
        )
        print("pushed", f"https://huggingface.co/datasets/{rid}")


if __name__ == "__main__":
    main()
