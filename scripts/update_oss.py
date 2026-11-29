"""Rewrite the open-source sections of README.md from the user's pull requests.

Finds every pull request the user opened in a public repository they don't
own, then rewrites two sections:

- between the OSS-TABLE markers, merged and open counts per repository;
- between the MERGED-LIST markers, one line per merged pull request, newest
  first, using the summary from oss.json or else the pull request's title.

Run daily by .github/workflows/update-oss.yml.
"""

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
CONFIG = json.loads(Path(__file__).with_name("oss.json").read_text(encoding="utf-8"))
USER = CONFIG["user"]
TABLE_MARKERS = ("<!-- OSS-TABLE:START -->", "<!-- OSS-TABLE:END -->")
LIST_MARKERS = ("<!-- MERGED-LIST:START -->", "<!-- MERGED-LIST:END -->")
TOKEN = os.environ.get("GITHUB_TOKEN", "")

# "fix(runner): ", "feat!: " and similar conventional-commit prefixes.
PREFIX = re.compile(r"^[a-z]+(\([^)]*\))?!?:\s*")


def api(url):
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "profile-readme-oss-table",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers)) as resp:
        return json.load(resp), resp.headers.get("Link", "")


def search_prs():
    query = f"author:{USER} is:pr -user:{USER}"
    url = "https://api.github.com/search/issues?" + urllib.parse.urlencode(
        {"q": query, "per_page": 100}
    )
    items = []
    while url:
        data, link = api(url)
        if data.get("incomplete_results"):
            sys.exit("GitHub returned incomplete search results; leaving README unchanged")
        items.extend(data["items"])
        match = re.search(r'<([^>]+)>;\s*rel="next"', link)
        url = match.group(1) if match else None
    return items


def repo_of(item):
    return item["repository_url"].split("/repos/", 1)[1]


def merged_at(item):
    return (item.get("pull_request") or {}).get("merged_at")


def public_repos(repos):
    """Repository metadata for the public, non-excluded repos in `repos`."""
    info = {}
    for repo in sorted(repos):
        if repo in CONFIG.get("exclude", []):
            continue
        data, _ = api(f"https://api.github.com/repos/{repo}")
        if not data.get("private"):
            info[repo] = data
    return info


def short(description, limit=90):
    """First sentence of a repository description, capped at `limit` characters."""
    text = (description or "").strip().split(". ")[0].rstrip(".")
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def pr_list_url(repo, extra):
    q = urllib.parse.quote_plus(f"is:pr author:{USER} {extra}".strip())
    return f"https://github.com/{repo}/pulls?q={q}"


def build_table(prs, repo_info):
    counts = {}
    for item in prs:
        entry = counts.setdefault(repo_of(item), {"merged": 0, "open": 0})
        if merged_at(item):
            entry["merged"] += 1
        elif item["state"] == "open":
            entry["open"] += 1

    rows = []
    for repo, entry in counts.items():
        if not (entry["merged"] or entry["open"]):
            continue
        description = CONFIG["descriptions"].get(repo) or short(
            repo_info[repo].get("description")
        )
        rows.append((repo, description.replace("|", "\\|").strip(), entry))

    rows.sort(key=lambda row: (-row[2]["merged"], -row[2]["open"], row[0].lower()))

    def cell(repo, n, extra):
        return f"[{n}]({pr_list_url(repo, extra)})" if n else "0"

    lines = ["| Project | What it is | Merged | Open |", "|---|---|---|---|"]
    for repo, description, entry in rows:
        lines.append(
            f"| [{repo}]({pr_list_url(repo, '')}) | {description} "
            f"| {cell(repo, entry['merged'], 'is:merged')} "
            f"| {cell(repo, entry['open'], 'is:open')} |"
        )
    return "\n".join(lines)


def summary(key, item):
    text = CONFIG.get("summaries", {}).get(key)
    if text:
        return text
    title = PREFIX.sub("", item["title"].strip())
    # Titles are plain text; keep `<task>`-style words from parsing as HTML.
    title = title.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    # Lower-case a leading capital ("Add x" -> "add x") but keep acronyms.
    return title[:1].lower() + title[1:] if title[1:2].islower() else title


def build_list(prs):
    """One line per merged pull request, plus `pending` ones, newest first."""
    hidden = set(CONFIG.get("hide", []))
    pending = CONFIG.get("pending", {})
    entries = []
    for item in prs:
        repo = repo_of(item)
        key = f"{repo}#{item['number']}"
        if key in hidden:
            continue
        date = merged_at(item)
        note = ""
        if not date:
            if key not in pending or item["state"] != "open":
                continue
            # Accepted on a branch other than the default (an integration
            # branch, say): listed with its note until the default takes it.
            date = pending[key].get("since", "")
            note = f" ({pending[key]['note']})"
        name = repo.split("/", 1)[1]
        line = f"- [{name}#{item['number']}]({item['html_url']}){note}: {summary(key, item)}"
        entries.append((date, line))
    entries.sort(key=lambda entry: entry[0], reverse=True)
    return "\n".join(line for _, line in entries)


def replace_between(text, markers, body):
    start, end = markers
    if start not in text or end not in text:
        sys.exit(f"README.md is missing the {start} / {end} markers")
    before, rest = text.split(start, 1)
    _, after = rest.split(end, 1)
    return f"{before}{start}\n{body}\n{end}{after}"


def main():
    text = README.read_text(encoding="utf-8")
    prs = search_prs()
    repo_info = public_repos({repo_of(item) for item in prs})
    prs = [item for item in prs if repo_of(item) in repo_info]
    updated = replace_between(text, TABLE_MARKERS, build_table(prs, repo_info))
    updated = replace_between(updated, LIST_MARKERS, build_list(prs))
    if updated != text:
        README.write_text(updated, encoding="utf-8", newline="\n")
        print("README.md updated")
    else:
        print("README.md already up to date")


if __name__ == "__main__":
    main()
