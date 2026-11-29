"""Rewrite the open-source table in README.md from the user's pull requests.

Finds every pull request the user opened in a public repository they don't
own, counts merged and open ones per repository, and replaces the text
between the OSS-TABLE markers. Run by .github/workflows/update-oss.yml.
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
CONFIG = json.loads((Path(__file__).with_name("oss.json")).read_text(encoding="utf-8"))
USER = CONFIG["user"]
START, END = "<!-- OSS-TABLE:START -->", "<!-- OSS-TABLE:END -->"
TOKEN = os.environ.get("GITHUB_TOKEN", "")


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


def short(description, limit=90):
    """First sentence of a repository description, capped at `limit` characters."""
    text = (description or "").strip().split(". ")[0].rstrip(".")
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def pr_list_url(repo, extra):
    q = urllib.parse.quote_plus(f"is:pr author:{USER} {extra}".strip())
    return f"https://github.com/{repo}/pulls?q={q}"


def build_table():
    counts = {}
    for item in search_prs():
        repo = item["repository_url"].split("/repos/", 1)[1]
        merged = bool(item.get("pull_request", {}).get("merged_at"))
        entry = counts.setdefault(repo, {"merged": 0, "open": 0})
        if merged:
            entry["merged"] += 1
        elif item["state"] == "open":
            entry["open"] += 1

    rows = []
    for repo, entry in counts.items():
        if repo in CONFIG["exclude"] or not (entry["merged"] or entry["open"]):
            continue
        info, _ = api(f"https://api.github.com/repos/{repo}")
        if info.get("private"):
            continue
        description = CONFIG["descriptions"].get(repo) or short(info.get("description"))
        rows.append((repo, description.replace("|", "\|").strip(), entry))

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


def main():
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        sys.exit(f"README.md is missing the {START} / {END} markers")
    before, rest = text.split(START, 1)
    _, after = rest.split(END, 1)
    updated = f"{before}{START}\n{build_table()}\n{END}{after}"
    if updated != text:
        README.write_text(updated, encoding="utf-8", newline="\n")
        print("README.md updated")
    else:
        print("README.md already up to date")


if __name__ == "__main__":
    main()
