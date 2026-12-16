#!/usr/bin/env python3
"""Update the Recent Releases section in README.md using stdlib only (0 pip deps)."""
from __future__ import annotations

import json
import os
import re
import urllib.request
from pathlib import Path

OWNER = os.environ.get("GITHUB_REPOSITORY_OWNER", "mortal7520")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
README_PATH = Path(__file__).resolve().parent.parent / "README.md"
START_MARKER = "<!-- recent_releases starts -->"
END_MARKER = "<!-- recent_releases ends -->"
MAX_ITEMS = 6


def gh_get(path: str) -> object:
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": f"{OWNER}-profile-updater",
            **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}),
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_latest_releases() -> list[dict[str, str]]:
    repos = gh_get(f"/users/{OWNER}/repos?type=owner&sort=pushed&per_page=30")
    items: list[dict[str, str]] = []
    for repo in repos:
        if repo.get("fork") or repo.get("private") or repo.get("archived"):
            continue
        name = repo["name"]
        if name.lower() == OWNER.lower():
            continue
        try:
            rel = gh_get(f"/repos/{OWNER}/{name}/releases/latest")
        except Exception:
            continue
        if rel.get("draft") or rel.get("prerelease"):
            continue
        published = (rel.get("published_at") or "")[:10]
        title = (rel.get("name") or rel["tag_name"]).strip()
        # Strip redundant leading repo title if already prefixed
        for prefix in (f"{name} {rel['tag_name']}", f"{name.replace('-', '')} {rel['tag_name']}"):
            if title.lower().startswith(prefix.lower()):
                title = title[len(prefix) :].lstrip(" -—:–")
        items.append(
            {
                "repo": name,
                "tag": rel["tag_name"],
                "url": rel["html_url"],
                "title": title,
                "date": published,
            }
        )
    items.sort(key=lambda x: x["date"], reverse=True)
    return items[:MAX_ITEMS]


def main() -> None:
    releases = fetch_latest_releases()
    if not releases:
        return
    lines = []
    for r in releases:
        suffix = f" — {r['title']}" if r["title"] else ""
        lines.append(f"- [**{r['repo']} `{r['tag']}`**]({r['url']}){suffix} *({r['date']})*")
    block = f"{START_MARKER}\n" + "\n".join(lines) + f"\n{END_MARKER}"
    content = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER), re.DOTALL)
    updated, count = pattern.subn(block, content, count=1)
    if count == 1 and updated != content:
        README_PATH.write_text(updated, encoding="utf-8")
        print(f"Updated {len(releases)} recent releases.")
    else:
        print("No changes.")


if __name__ == "__main__":
    main()
