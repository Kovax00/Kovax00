#!/usr/bin/env python3
"""Update the pure-ASCII telemetry block inside Kovax00's profile README.md."""

import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone

USERNAME = os.environ.get("GITHUB_USERNAME", "Kovax00")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README_PATH = os.path.join(ROOT_DIR, "README.md")

START_MARKER = "<!-- TELEMETRY:START -->"
END_MARKER = "<!-- TELEMETRY:END -->"

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    login
    createdAt
    followers { totalCount }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC) {
      totalCount
      nodes {
        name
        isFork
        stargazerCount
        forkCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node { name }
          }
        }
      }
    }
    contributionsCollection {
      contributionCalendar {
        totalContributions
      }
    }
  }
}
"""


def fetch_github_data(username: str, token: str) -> dict:
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": username}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "Kovax00-ASCII-Telemetry",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "errors" in data:
        raise RuntimeError(f"GraphQL error: {data['errors']}")
    return data["data"]["user"]


def format_size(byte_count: int) -> str:
    if byte_count >= 1024 * 1024:
        return f"{byte_count / (1024 * 1024):.2f} MB"
    return f"{byte_count / 1024:.0f} KB"


def build_ascii_telemetry(user: dict) -> str:
    repos = user["repositories"]["nodes"]
    public_repos = user["repositories"]["totalCount"]
    followers = user["followers"]["totalCount"]
    total_stars = sum(r["stargazerCount"] for r in repos)
    total_forks = sum(r["forkCount"] for r in repos)
    yearly_contribs = user["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    created_dt = datetime.fromisoformat(user["createdAt"].replace("Z", "+00:00"))
    member_since = created_dt.strftime("%b %Y").upper()
    updated_str = datetime.now(timezone.utc).strftime("%Y-%m-%d UTC")

    orig_repos = [
        r for r in repos if not r["isFork"] and r["name"].lower() != USERNAME.lower()
    ]
    lang_bytes: dict[str, int] = {}
    lang_repos: dict[str, int] = {}
    for repo in orig_repos:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            lang_bytes[name] = lang_bytes.get(name, 0) + edge["size"]
            lang_repos[name] = lang_repos.get(name, 0) + 1

    total_bytes = sum(lang_bytes.values()) or 1
    sorted_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)[:6]

    # Exact 80-column ASCII telemetry frame
    # Column widths inside borders: 18 + 1 + 19 + 1 + 19 + 1 + 19 = 78 inner chars (+2 borders = 80)
    header_left = f"  GITHUB TELEMETRY // @{USERNAME}"
    header_right = f"SINCE {member_since} · SYNC {updated_str}  "
    header_pad = max(1, 78 - len(header_left) - len(header_right))
    header_line = f"│{header_left}{' ' * header_pad}{header_right}│"

    c1 = f"  STARS    {total_stars:>5}  "
    c2 = f"  FOLLOWERS {followers:>5}  "
    c3 = f"  REPOS     {public_repos:>5}  "
    c4 = f"  ACTIVITY  {yearly_contribs:>5}  "
    stats_line = f"│{c1}│{c2}│{c3}│{c4}│"
    assert len(header_line) == 80 and len(stats_line) == 80, (len(header_line), len(stats_line))

    lines = [
        "```text",
        "┌──────────────────────────────────────────────────────────────────────────────┐",
        header_line,
        "├──────────────────┬───────────────────┬───────────────────┬───────────────────┤",
        stats_line,
        "└──────────────────┴───────────────────┴───────────────────┴───────────────────┘",
        "",
        f"CODEBASE DISTRIBUTION · {len(orig_repos)} ORIGINAL PUBLIC REPOS · {format_size(total_bytes)} · {total_forks} FORKS",
        "────────────────────────────────────────────────────────────────────────────────",
    ]

    bar_len = 40
    for name, size in sorted_langs:
        pct = (size / total_bytes) * 100.0
        filled = round((size / total_bytes) * bar_len)
        if filled == 0 and pct >= 0.5:
            filled = 1
        bar = "█" * filled + "░" * (bar_len - filled)
        rcount = lang_repos[name]
        rlabel = "1 repo" if rcount == 1 else f"{rcount} repos"
        lines.append(f"{name:<12}[{bar}]  {pct:5.1f}%   ({rlabel})")

    lines.append("```")
    return "\n".join(lines)


def main() -> int:
    input_json = os.environ.get("GITHUB_DATA_JSON")
    if input_json:
        with open(input_json, "r", encoding="utf-8-sig") as f:
            raw = json.load(f)
        user = raw["data"]["user"] if "data" in raw else raw
    else:
        if not TOKEN:
            print("Error: GITHUB_TOKEN or GH_TOKEN environment variable is required.", file=sys.stderr)
            return 1
        user = fetch_github_data(USERNAME, TOKEN)

    block = build_ascii_telemetry(user)

    with open(README_PATH, "r", encoding="utf-8") as f:
        readme = f.read()

    pattern = re.compile(
        re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER),
        re.DOTALL,
    )
    if not pattern.search(readme):
        print("Error: telemetry markers not found in README.md", file=sys.stderr)
        return 1

    updated = pattern.sub(f"{START_MARKER}\n{block}\n{END_MARKER}", readme)
    with open(README_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(updated)

    print(f"Updated ASCII telemetry block in {README_PATH}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
