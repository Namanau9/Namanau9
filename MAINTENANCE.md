# Running the Outer Ring

Use Python 3.11 or later from the repo root. Builds use the standard library. Node is only needed for syntax checks. The game works by opening [docs/index.html](docs/index.html) directly.

1. Edit [profile prose](data/profile.md) and [shared records](data/world.json). The renderer replaces named tokens in the prose. Keep project order aligned with the printed portraits, station IDs and questions in [game.js](docs/game.js).
2. Run `python scripts/build.py` and `python scripts/validate.py`. Inspect the README, then commit the sources and generated views together. The default build works offline.
3. For a fresh calendar run `python scripts/fetch.py` before building. Review the diff, especially PR titles. Do not put credentials in these files.
4. For a browser smoke test, install Playwright with `python -m pip install playwright` and `python -m playwright install chromium`, then run `python scripts/playtest.py`.

## Public activity

The [fetcher](scripts/fetch.py) calls anonymous GitHub REST endpoints for owned public repositories, authored PRs and commit search, plus the public contributions page. No personal token is needed. Calendar tiles retain only public intensity levels. The calendar can include anonymous activity if GitHub shows it. Counts come from different indexes and can change as visibility and indexing change. Commit search covers indexed commits on default branches. It includes the profile repo. Bot-authored refreshes earn no Naman commit XP. Language bars count one primary language per non-fork, including the profile. Push dates indicate repo activity and do not establish personal authorship.

XP = indexed commits + 5 × non-fork public repositories + 10 × merged public PRs. Level = 1 + floor(XP / 100). The calendar and open PRs earn no points. Daily dialogue uses the UTC date to choose a location, speaker and line.

## Actions and deployment

- [Validation](.github/workflows/validate-profile.yml) has read-only access. Pushes outside gh-pages and pull requests verify deterministic output, local references, SVG structure and game syntax. The review branch also exercises a fresh fetch without committing it.
- [Refresh](.github/workflows/update-profile.yml) runs on main at 02:23 UTC daily or from Actions → Update profile → Run workflow. It needs contents write for the repository token. Branch rules must allow that push. Only the snapshot, README and activity SVG are staged. A failing request, invalid response, validation failure or conflicting push leaves the prior commit intact. Re-run after a rate limit resets. If calendar markup changes, update the parser and verify the dates. Disable either workflow from its Actions menu or remove its YAML. No other scheduled jobs are needed.
- GitHub Pages serves the root of gh-pages over HTTPS. The game uses a separate snapshot of docs. After game changes, run `git subtree push --prefix=docs origin gh-pages` from the publishing checkout with its original history. If a squash merge splits the histories, branch from origin/gh-pages and commit a fresh copy of docs there instead. No force push is required. The scheduled profile graphics do not appear in the game. Disable the site in Settings → Pages. Progress lives in localStorage under codebound:outer-ring:1. Restart clears progress. No analytics or external scripts run.

## Evidence

Project links in the README lead to each implementation and its documentation. Role, academic score, work history, competition results, qualifications and paper acceptance come from the author's profile brief and résumé. The current brief takes precedence for the score and role title. Acceptance does not imply publication. No private PRs or résumé files are distributed.
