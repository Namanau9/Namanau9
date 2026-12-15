"""Build all views from the same frozen public snapshot."""

import json
import re
from datetime import date
from html import escape
from pathlib import Path

from art import coords, plates, stats


def read(name):
    return Path(name).read_text(encoding="utf8")


def write(name, text):
    Path(name).write_text(text.rstrip() + "\n", encoding="utf8", newline="\n")


def mission(p, i):
    links = []
    if p["repo"]:
        links.append(f"[Repository]({d['github']}/{p['repo']})")
    if p["demo"]:
        links.append(f"[Open app]({p['demo']})")
    if not links:
        links.append("[Guild record](#guild-history)")
    return f"""### {p["name"]}

<img align="left" width="24%" src="docs/art/print{i}.jpg" alt="{p["title"]} • mission {i}">

**{i:02} / {p["title"]}** · {p["status"]}

*{p["problem"]}*

{p["work"]}

{p["result"]}

{" / ".join(links)}

<br clear="left">"""


def pr_link(row):
    url, title, state = row
    assert re.fullmatch(r"https://github.com/[\w.-]+/[\w.-]+/pull/\d+", url)
    title = re.sub(r"([\\\[\]*_~`])", r"\\\1", escape(title)).replace("@", "&#64;")
    return (
        f"- **{state}** · [{url.split('/')[4]} #{url.split('/')[-1]}]({url}) · {title}"
    )


d = json.loads(read("data/world.json"))
a = json.loads(read("data/activity.json"))
plates(d)
xp, langs = stats(a)
own = [r for r in a["repos"] if not r[3]]
latest = sorted(
    (r for r in own if r[0] != "Namanau9"), key=lambda r: r[2], reverse=True
)[:3]
day = date.fromisoformat(a["date"]).toordinal()
place = d["places"][day % 10]
npc = [
    "The lifts only go up after the tests pass.",
    "I saved your seat. Did you save your work?",
    "Your future self has filed a documentation issue.",
    "You can leave the side quest for tomorrow.",
    "A quiet log is worth checking twice.",
    "The map is cached. The weather is not.",
    "I found a TODO older than this guild.",
][day % 7]
encounter = f"{['A courier', 'A lost compiler', 'A maintenance drone', 'The last librarian', 'A night porter', 'A rogue cursor'][day % 6]} at {place} says “{npc}”"
active = sum(v != "0" for v in a["levels"])
activity = f"""**{a["date"]} UTC** · {len(a["repos"])} public repositories ({len(own)} non-forks) · {a["commits"]} indexed commits · {a["pr_count"]} public PRs opened · {a["merged"]} merged

**Level {xp // 100 + 1}** · {xp} XP · {100 - xp % 100} to next level. Fictional game points only. Each indexed public commit earns 1, each non-fork public repository 5 and each merged public PR 10. Levels start at 1 and advance every 100 XP.

The dungeon starts {a["start"]}. Read down each week, then across. GitHub’s public calendar shows **{active} active days**. Brighter rooms mark more activity. The chart counts primary languages across non-forks.

{" · ".join(f"{k} × {v}" for k, v in langs.most_common())}

**Latest public pull requests**

{chr(10).join(map(pr_link, a["prs"]))}

**Recently pushed repositories** · {" · ".join(f"[{n}]({d['github']}/{n}) ({t})" for n, _, t, _ in latest)}

[Activity and scoring notes](MAINTENANCE.md)"""
legend = [f"[{i + 1:02} {n}](#{d['links'][i]})" for i, n in enumerate(d["places"])]
roles = [
    "Education",
    "Programming",
    "Machine learning",
    "Backend",
    "Data",
    "DevOps",
    "Internship",
    "ML evaluation",
    "Voice research",
    "Next steps",
]
values = dict(
    d,
    studio=d["projects"][6]["demo"],
    face=d["projects"][2]["demo"],
    legend="| Eastbound | Westbound |\n|---|---|\n"
    + "\n".join(
        f"| {legend[i]} · {roles[i]} | {legend[i + 5]} · {roles[i + 5]} |"
        for i in range(5)
    ),
    missions="\n\n".join(mission(p, i) for i, p in enumerate(d["projects"], 1)),
    skills="\n\n".join(
        f"#### {n}\n\n{x} · {y} — [Field record](#{ref})"
        for (n, x, y), ref in zip(
            d["skills"],
            [
                "side-contracts",
                "modelhunter",
                "parkinsons-voice-analyser",
                "voxstream",
                "nuclear-insights",
                "voxstream",
            ],
        )
    ),
    items="\n".join(f"- **{n}** · {l}" for n, l in d["items"]),
    activity=activity,
    npc=encounter,
    trail="Latest public work appears in the [review queue](#impact-report). "
    + (
        f"{a['prs'][0][0].split('/')[4]} is the most recent submission in this snapshot."
        if a["prs"]
        else ""
    ),
)
write(
    "README.md", re.sub(r"@([a-z]+)", lambda m: values[m[1]], read("data/profile.md"))
)
write(
    "docs/world.js",
    "const world = " + json.dumps(dict(d, coords=coords), ensure_ascii=False, indent=2),
)
