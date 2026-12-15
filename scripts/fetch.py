"""Fetch only anonymous public data. Replace cache after all requests succeed."""

import datetime as dt
import json
import re
from pathlib import Path
from urllib.request import Request, urlopen


def get(path):
    url = path if path.startswith("https:") else "https://api.github.com/" + path
    with urlopen(
        Request(url, headers={"User-Agent": "codebound-profile"}), timeout=30
    ) as r:
        raw = r.read().decode()
        return raw if "text/html" in r.headers["Content-Type"] else json.loads(raw)


def collect():
    repos = []
    for page in range(1, 101):
        batch = get(f"users/Namanau9/repos?type=owner&per_page=100&page={page}")
        repos.extend(
            [r["name"], r["language"], r["pushed_at"][:10], r["fork"]]
            for r in batch
            if not r["private"]
        )
        if len(batch) < 100:
            break
    prs = get(
        "search/issues?q=author:Namanau9+type:pr+is:public&sort=created&per_page=5"
    )
    merged = get("search/issues?q=author:Namanau9+is:pr+is:merged+is:public&per_page=1")
    commits = get("search/commits?q=author:Namanau9&sort=committer-date&per_page=1")
    if any(x["incomplete_results"] for x in (prs, merged, commits)) or not repos:
        raise ValueError("Partial GitHub results")
    html = get("https://github.com/users/Namanau9/contributions")
    days = sorted(
        re.findall(r'data-date="([0-9-]{10})"[^>]*data-level="([0-4])"', html)
    )
    today = dt.datetime.now(dt.UTC).date()
    if len(days) < 364 or abs((today - dt.date.fromisoformat(days[-1][0])).days) > 2:
        raise ValueError("Calendar missing or stale")
    return {
        "date": str(today),
        "repos": sorted(repos),
        "pr_count": prs["total_count"],
        "merged": merged["total_count"],
        "commits": commits["total_count"],
        "prs": [
            [
                p["html_url"],
                p["title"],
                "merged" if p["pull_request"].get("merged_at") else p["state"],
            ]
            for p in prs["items"]
        ],
        "start": days[0][0],
        "levels": "".join(v for _, v in days),
    }


if __name__ == "__main__":
    data = collect()
    path = Path("data/activity.json")
    path.with_suffix(".tmp").write_text(
        json.dumps(data, indent=2) + "\n", encoding="utf8"
    )
    path.with_suffix(".tmp").replace(path)
