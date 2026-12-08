#!/usr/bin/env python3
"""Generate the profile's stats and language SVGs from the public GitHub API.

The workflow runs this daily. It uses only the standard library so the Action
does not need a dependency install step.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
OWNER = os.environ.get("GITHUB_REPOSITORY_OWNER", "Athaher-Sayem")
TOKEN = os.environ.get("GITHUB_TOKEN", "")

API = "https://api.github.com"
GRAPHQL = "https://api.github.com/graphql"
HEADERS = {
    "Accept": "application/vnd.github+json",
    "Authorization": f"Bearer {TOKEN}",
    "User-Agent": "athaher-profile-stats",
    "X-GitHub-Api-Version": "2022-11-28",
}

# Extensions that count toward the language card. Markup, styling and notebooks
# are intentionally excluded so the card measures implementation languages, not
# vendored assets or notebook output bloat.
EXTENSIONS = {
    ".py": "Python",
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
    ".js": "JavaScript",
    ".jsx": "JavaScript",
    ".mjs": "JavaScript",
    ".cjs": "JavaScript",
    ".java": "Java",
    ".c": "C",
    ".h": "C",
    ".cpp": "C++",
    ".cc": "C++",
    ".cxx": "C++",
    ".hpp": "C++",
    ".cs": "C#",
    ".go": "Go",
    ".rs": "Rust",
    ".php": "PHP",
    ".rb": "Ruby",
    ".kt": "Kotlin",
    ".swift": "Swift",
    ".sql": "SQL",
    ".sh": "Shell",
    ".ps1": "PowerShell",
}

EXCLUDED_PARTS = {
    ".git",
    "node_modules",
    "showcase-design",
    "staticfiles",
    "dist",
    "build",
    ".next",
    "venv",
    ".venv",
    "site-packages",
    "vendor",
    "docs",
    "assets",
    "coverage",
    "__pycache__",
}

THEMES = {
    "dark": {
        "bg": "#070B1A",
        "panel": "#0B1026",
        "stroke": "#1E293B",
        "text": "#E2E8F0",
        "title": "#F8FAFC",
        "muted": "#94A3B8",
        "track": "#172033",
        "bar_end": "#22D3EE",
        "bar_start": "#7C3AED",
        "glow": "#7C3AED",
    },
    "light": {
        "bg": "#F8FAFC",
        "panel": "#FFFFFF",
        "stroke": "#E2E8F0",
        "text": "#334155",
        "title": "#0F172A",
        "muted": "#64748B",
        "track": "#EEF2F7",
        "bar_end": "#0891B2",
        "bar_start": "#6D28D9",
        "glow": "#6D28D9",
    },
}


def api_get(path: str) -> dict:
    req = urllib.request.Request(f"{API}{path}", headers=HEADERS)
    with urllib.request.urlopen(req, timeout=60) as response:
        return json.load(response)


def graphql(query: str, variables: dict) -> dict:
    payload = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        GRAPHQL,
        data=payload,
        headers={**HEADERS, "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as response:
        body = json.load(response)
    if body.get("errors"):
        raise RuntimeError("; ".join(err["message"] for err in body["errors"]))
    return body["data"]


PROFILE_QUERY = """
query Profile($login: String!) {
  user(login: $login) {
    login
    followers { totalCount }
    repositories(first: 100, privacy: PUBLIC, isFork: false, ownerAffiliations: OWNER) {
      totalCount
      nodes {
        name
        stargazerCount
        defaultBranchRef { name }
        languages(first: 12) {
          edges { size node { name } }
        }
      }
    }
    contributionsCollection {
      contributionCalendar { totalContributions }
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
    }
  }
}
"""


def fetch_profile() -> dict:
    data = graphql(PROFILE_QUERY, {"login": OWNER})
    user = data["user"]
    repos = user["repositories"]["nodes"]
    return {
        "followers": user["followers"]["totalCount"],
        "repos": user["repositories"]["totalCount"],
        "stars": sum(repo["stargazerCount"] for repo in repos),
        "contributions": user["contributionsCollection"]["contributionCalendar"]["totalContributions"],
        "commits": user["contributionsCollection"]["totalCommitContributions"],
        "pull_requests": user["contributionsCollection"]["totalPullRequestContributions"],
        "issues": user["contributionsCollection"]["totalIssueContributions"],
        "repo_nodes": repos,
    }


def fetch_languages(repos: list[dict]) -> Counter:
    totals: Counter = Counter()
    for repo in repos:
        branch = (repo.get("defaultBranchRef") or {}).get("name")
        if not branch:
            continue
        try:
            tree = api_get(f"/repos/{OWNER}/{repo['name']}/git/trees/{branch}?recursive=1")
        except urllib.error.HTTPError as exc:
            print(f"skip {repo['name']}: tree HTTP {exc.code}", file=sys.stderr)
            tree = None
        except Exception as exc:
            print(f"skip {repo['name']}: {exc}", file=sys.stderr)
            tree = None

        if tree and not tree.get("truncated"):
            for item in tree.get("tree", []):
                if item.get("type") != "blob":
                    continue
                parts = set(item.get("path", "").split("/"))
                if parts & EXCLUDED_PARTS:
                    continue
                path = item.get("path", "").lower()
                if path.endswith((".min.js", ".map", "package-lock.json", "pnpm-lock.yaml")):
                    continue
                suffix = Path(path).suffix
                language = EXTENSIONS.get(suffix)
                if language:
                    totals[language] += int(item.get("size") or 0)
        elif tree:
            # Tree API truncates very large repositories. Fall back to the
            # language endpoint for that repo and keep only implementation
            # languages.
            try:
                langs = api_get(f"/repos/{OWNER}/{repo['name']}/languages")
                for name, size in langs.items():
                    if name in EXTENSIONS.values():
                        totals[name] += int(size)
            except Exception as exc:
                print(f"skip languages {repo['name']}: {exc}", file=sys.stderr)

    if not totals:
        # Last-resort fallback from the GraphQL language edges.
        for repo in repos:
            for edge in (repo.get("languages") or {}).get("edges", []):
                name = edge["node"]["name"]
                if name in EXTENSIONS.values():
                    totals[name] += int(edge.get("size") or 0)
    return totals


def number(value: int) -> str:
    return f"{value:,}"


def defs(theme: dict) -> str:
    return f"""
  <defs>
    <linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{theme['bar_start']}" />
      <stop offset="100%" stop-color="{theme['bar_end']}" />
    </linearGradient>
    <radialGradient id="glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{theme['glow']}" stop-opacity="0.20" />
      <stop offset="100%" stop-color="{theme['glow']}" stop-opacity="0" />
    </radialGradient>
  </defs>"""


def stats_svg(profile: dict, theme_name: str) -> str:
    t = THEMES[theme_name]
    width, height = 720, 220
    updated = datetime.now(timezone.utc).strftime("%b %d, %Y")
    metrics = [
        ("contributions", profile["contributions"]),
        ("commits", profile["commits"]),
        ("public repos", profile["repos"]),
        ("stars", profile["stars"]),
    ]
    columns = 4
    gap = 12
    left = 36
    usable = width - left * 2
    col_width = (usable - gap * (columns - 1)) / columns
    metric_markup = []
    for index, (label, value) in enumerate(metrics):
        x = left + index * (col_width + gap)
        metric_markup.append(
            f'<text x="{x:.1f}" y="142" font-size="28" font-weight="700" fill="{t["title"]}">{number(value)}</text>'
            f'<text x="{x:.1f}" y="163" font-size="11" font-weight="500" fill="{t["muted"]}">{escape(label)}</text>'
        )
    return f"""<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="stats-title stats-desc">
  <title id="stats-title">GitHub activity for {escape(OWNER)}</title>
  <desc id="stats-desc">{profile['contributions']} contributions, {profile['commits']} commits, {profile['repos']} public repositories and {profile['stars']} stars in the last year.</desc>
  {defs(t)}
  <rect width="{width}" height="{height}" rx="24" fill="{t["panel"]}" />
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="23.5" stroke="{t["stroke"]}" />
  <rect x="0" y="0" width="{width}" height="{height}" rx="24" fill="url(#glow)" opacity="0.5" />
  <text x="{left}" y="50" font-family="'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif" font-size="18" font-weight="650" fill="{t["title"]}">GitHub activity</text>
  <text x="{left}" y="72" font-family="'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif" font-size="12" fill="{t["muted"]}">The last twelve months, in numbers.</text>
  <rect x="{left}" y="90" width="118" height="2" rx="1" fill="url(#bar)" />
  <g font-family="'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif">
    {''.join(metric_markup)}
  </g>
  <text x="{left}" y="194" font-family="'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif" font-size="11" fill="{t["muted"]}">{profile['repos']} public repos · source: GitHub API</text>
  <text x="{width - left}" y="194" text-anchor="end" font-family="'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif" font-size="11" fill="{t["muted"]}">updated {updated}</text>
</svg>"""


def languages_svg(totals: Counter, theme_name: str) -> str:
    t = THEMES[theme_name]
    top = totals.most_common(6)
    width = 720
    left = 36
    row_height = 31
    top_offset = 116
    height = top_offset + len(top) * row_height + 44
    updated = datetime.now(timezone.utc).strftime("%b %d, %Y")
    overall = sum(totals.values()) or 1
    maximum = max((value for _, value in top), default=1)
    rows = []
    for index, (name, value) in enumerate(top):
        y = top_offset + index * row_height
        pct = 100 * value / overall
        bar_width = 430 * value / maximum
        rows.append(
            f'<text x="{left}" y="{y + 10}" font-family="\'Segoe UI\', \'Inter\', \'Helvetica Neue\', Arial, sans-serif" font-size="12" font-weight="600" fill="{t["text"]}">{escape(name)}</text>'
            f'<rect x="146" y="{y}" width="430" height="10" rx="5" fill="{t["track"]}" />'
            f'<rect x="146" y="{y}" width="{bar_width:.1f}" height="10" rx="5" fill="url(#bar)" />'
            f'<text x="{width - left}" y="{y + 10}" text-anchor="end" font-family="\'Segoe UI\', \'Inter\', \'Helvetica Neue\', Arial, sans-serif" font-size="11" fill="{t["muted"]}">{pct:.1f}%</text>'
        )
    note = "Source bytes across public repositories. Markup, styling and notebooks excluded."
    return f"""<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="lang-title lang-desc">
  <title id="lang-title">Language footprint for {escape(OWNER)}</title>
  <desc id="lang-desc">Top implementation languages by source bytes across public repositories.</desc>
  {defs(t)}
  <rect width="{width}" height="{height}" rx="24" fill="{t["panel"]}" />
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="23.5" stroke="{t["stroke"]}" />
  <rect x="0" y="0" width="{width}" height="{height}" rx="24" fill="url(#glow)" opacity="0.35" />
  <text x="{left}" y="50" font-family="'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif" font-size="18" font-weight="650" fill="{t["title"]}">Language footprint</text>
  <text x="{left}" y="72" font-family="'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif" font-size="12" fill="{t["muted"]}">{escape(note)}</text>
  <rect x="{left}" y="90" width="118" height="2" rx="1" fill="url(#bar)" />
  <g>
    {''.join(rows)}
  </g>
  <text x="{left}" y="{height - 16}" font-family="'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif" font-size="10.5" fill="{t["muted"]}">updated {updated}</text>
  <text x="{width - left}" y="{height - 16}" text-anchor="end" font-family="'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif" font-size="10.5" fill="{t["muted"]}">{overall:,} source bytes</text>
</svg>"""


def write_if_changed(path: Path, content: str) -> bool:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    path.write_text(content, encoding="utf-8")
    return True


def main() -> int:
    if not TOKEN:
        print("GITHUB_TOKEN is not set; keeping existing assets.", file=sys.stderr)
        return 0
    try:
        profile = fetch_profile()
        totals = fetch_languages(profile["repo_nodes"])
    except Exception as exc:
        print(f"stats generation failed: {exc}", file=sys.stderr)
        return 0

    changed = False
    for theme_name in ("light", "dark"):
        changed |= write_if_changed(ASSETS / f"stats-{theme_name}.svg", stats_svg(profile, theme_name))
        changed |= write_if_changed(ASSETS / f"top-langs-{theme_name}.svg", languages_svg(totals, theme_name))

    print(
        f"contributions={profile['contributions']} commits={profile['commits']} "
        f"stars={profile['stars']} repos={profile['repos']} followers={profile['followers']}"
    )
    print("languages=" + ", ".join(f"{name}:{size}" for name, size in totals.most_common(6)))
    print("updated" if changed else "no changes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
