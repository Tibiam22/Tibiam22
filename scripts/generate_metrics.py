"""Render a portable, forum-safe SVG from selected public GitHub repositories."""
import datetime as dt
import html
import json
import os
from collections import Counter
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

OWNER = "Tibiam22"
REPOS = ("PaceIQ-Community", "jira-analytics", "Pedal-sensors", "Kenect-F1-Data-Project", "homelab")
API = "https://api.github.com"
OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "activity.svg"


def get(path, query=None):
    url = API + path + ("?" + urlencode(query) if query else "")
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "Tibiam22-portfolio-metrics",
               "X-GitHub-Api-Version": "2022-11-28"}
    if os.environ.get("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return json.load(response), response.headers.get("Link", "")


def collect(now):
    today = now.date()
    monday = today - dt.timedelta(days=today.weekday())
    first = monday - dt.timedelta(weeks=7)
    weeks = [first + dt.timedelta(weeks=i) for i in range(8)]
    commits, languages = Counter(), Counter()
    stars = forks = 0
    for name in REPOS:
        base = f"/repos/{OWNER}/{name}"
        repo, _ = get(base)
        if repo.get("private") or repo.get("fork"):
            raise ValueError(f"Refusing to include private or forked repository {name}")
        stars += int(repo["stargazers_count"])
        forks += int(repo["forks_count"])
        repo_languages, _ = get(base + "/languages")
        languages.update(repo_languages)
        seen = set()
        for page in range(1, 21):
            records, links = get(base + "/commits", {
                "sha": repo["default_branch"],
                "since": first.isoformat() + "T00:00:00Z",
                "until": now.isoformat(),
                "per_page": 100, "page": page,
            })
            for record in records:
                if record["sha"] in seen:
                    continue
                seen.add(record["sha"])
                day = dt.date.fromisoformat(record["commit"]["committer"]["date"][:10])
                week = day - dt.timedelta(days=day.weekday())
                if week in weeks:
                    commits[week] += 1
            if 'rel="next"' not in links:
                break
        else:
            raise ValueError(f"Commit page limit exceeded for {name}; refusing partial counts")
    return stars, forks, languages, weeks, commits


def render(now, stars, forks, languages, weeks, commits):
    def xtext(x, y, content, size=15, color="#b8d1e5", weight="400", anchor="start"):
        return (f'<text x="{x}" y="{y}" fill="{color}" font-family="system-ui,sans-serif" '
                f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">'
                f'{html.escape(str(content))}</text>')

    items = ['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="290" viewBox="0 0 960 290" role="img">',
             '<title>Selected original public project metrics and recent default-branch activity</title>',
             '<rect x="1" y="1" width="958" height="288" rx="14" fill="#101820" stroke="#294d63"/>']
    items += [xtext(25, 32, "SELECTED PUBLIC PROJECTS", 15, "#67e8f9", "700"),
              xtext(935, 32, f"Snapshot {now:%Y-%m-%d} UTC", 12, "#94a3b8", anchor="end")]
    for i, (value, label) in enumerate(((len(REPOS), "repositories"), (stars, "stars"), (forks, "forks"))):
        x = 25 + i * 142
        items.extend([xtext(x, 76, value, 29, "#f0f7ff", "700"), xtext(x, 97, label, 12)])
    items.extend([xtext(25, 134, "Default-branch commits per UTC week", 14, "#f0f7ff", "600"),
                  '<path d="M25 241H490" stroke="#526a7a"/>'])
    peak = max([1] + [commits[w] for w in weeks])
    for i, week in enumerate(weeks):
        x = 33 + i * 57
        count = commits[week]
        height = 72 * count / peak
        items += [f'<rect x="{x}" y="{241-height:.1f}" width="35" height="{max(1,height):.1f}" rx="3" fill="#22d3ee" opacity="{0.65 if i==7 else 1}"/>',
                  xtext(x+17, 233-height, count, 11, "#f0f7ff", anchor="middle"),
                  xtext(x+17, 256, week.strftime("%m/%d"), 10, anchor="middle")]
    items += [xtext(25, 277, "Latest week is partial", 11, "#94a3b8"),
              '<path d="M515 49V264" stroke="#294d63"/>',
              xtext(540, 76, "Tracked language bytes", 17, "#f0f7ff", "600")]
    total = sum(languages.values())
    for i, (language, value) in enumerate(languages.most_common(5)):
        ratio = value / total if total else 0
        y = 106 + i * 31
        items.extend([xtext(540, y, language, 12), xtext(935, y, f"{ratio:.1%}", 12, anchor="end"),
                      f'<rect x="540" y="{y+6}" width="395" height="7" rx="3" fill="#253c4b"/>',
                      f'<rect x="540" y="{y+6}" width="{395*ratio:.1f}" height="7" rx="3" fill="#22d3ee"/>'])
    items += ['</svg>']
    return "\n".join(items) + "\n"


def main():
    now = dt.datetime.now(dt.timezone.utc)
    snapshot = render(now, *collect(now))
    OUTPUT.write_text(snapshot, encoding="utf-8")


if __name__ == "__main__":
    main()
