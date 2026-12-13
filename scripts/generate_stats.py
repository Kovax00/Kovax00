#!/usr/bin/env python3
"""Generate custom Cyber / Red-Team SVG telemetry cards for Kovax00's GitHub profile."""

import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from html import escape

USERNAME = os.environ.get("GITHUB_USERNAME", "Kovax00")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")

LANG_COLORS = {
    "Kotlin": "#A855F7",
    "Python": "#00E5FF",
    "C++": "#FF2A55",
    "C": "#FB7185",
    "Shell": "#10B981",
    "PowerShell": "#38BDF8",
    "CMake": "#F59E0B",
    "Assembly": "#F43F5E",
    "Rust": "#FB923C",
    "Go": "#22D3EE",
    "JavaScript": "#FACC15",
    "TypeScript": "#60A5FA",
}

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
            node { name color }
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
            "User-Agent": "Kovax00-Profile-Telemetry",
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


def render_stats_svg(user: dict, updated_str: str) -> str:
    repos = user["repositories"]["nodes"]
    public_repos = user["repositories"]["totalCount"]
    followers = user["followers"]["totalCount"]
    total_stars = sum(r["stargazerCount"] for r in repos)
    total_forks = sum(r["forkCount"] for r in repos)
    yearly_contribs = user["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    created_dt = datetime.fromisoformat(user["createdAt"].replace("Z", "+00:00"))
    member_since = created_dt.strftime("%b %Y")

    icon_paths = {
        "star": '<path d="M8 1.4l1.95 4 4.4.64-3.18 3.1.75 4.38L8 11.45 4.08 13.52l.75-4.38-3.18-3.1 4.4-.64L8 1.4z" fill="none" stroke="{c}" stroke-width="1.4" stroke-linejoin="round"/>',
        "users": '<circle cx="6.2" cy="5.2" r="2.3" fill="none" stroke="{c}" stroke-width="1.4"/><path d="M1.8 13.2c.4-2.3 2.1-3.6 4.4-3.6s4 1.3 4.4 3.6" fill="none" stroke="{c}" stroke-width="1.4" stroke-linecap="round"/><circle cx="11.4" cy="5.8" r="1.7" fill="none" stroke="{c}" stroke-width="1.2"/><path d="M11.6 9.8c1.5.2 2.6 1.2 2.9 2.9" fill="none" stroke="{c}" stroke-width="1.2" stroke-linecap="round"/>',
        "repo": '<rect x="2.5" y="1.8" width="11" height="12.4" rx="1.8" fill="none" stroke="{c}" stroke-width="1.4"/><line x1="5.5" y1="5.2" x2="10.5" y2="5.2" stroke="{c}" stroke-width="1.3" stroke-linecap="round"/><line x1="5.5" y1="8.2" x2="10.5" y2="8.2" stroke="{c}" stroke-width="1.3" stroke-linecap="round"/><line x1="5.5" y1="11.2" x2="8.5" y2="11.2" stroke="{c}" stroke-width="1.3" stroke-linecap="round"/>',
        "fork": '<circle cx="4.5" cy="3.5" r="1.8" fill="none" stroke="{c}" stroke-width="1.4"/><circle cx="11.5" cy="3.5" r="1.8" fill="none" stroke="{c}" stroke-width="1.4"/><circle cx="8" cy="12.5" r="1.8" fill="none" stroke="{c}" stroke-width="1.4"/><path d="M4.5 5.3v1.6c0 1.4 1.5 2 3.5 2s3.5-.6 3.5-2V5.3M8 8.9v1.8" fill="none" stroke="{c}" stroke-width="1.4" stroke-linecap="round"/>',
        "pulse": '<polyline points="1.5,8.5 4.4,8.5 6.2,3.4 9.2,12.6 11.2,7.2 14.5,7.2" fill="none" stroke="{c}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>',
        "clock": '<circle cx="8" cy="8" r="6" fill="none" stroke="{c}" stroke-width="1.4"/><polyline points="8,4.6 8,8.2 10.6,9.8" fill="none" stroke="{c}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>',
    }

    tiles = [
        ("TOTAL STARS", str(total_stars), "#FF2A55", "star"),
        ("FOLLOWERS", str(followers), "#00E5FF", "users"),
        ("PUBLIC REPOS", str(public_repos), "#A855F7", "repo"),
        ("TOTAL FORKS", str(total_forks), "#10B981", "fork"),
        ("YEARLY ACTIVITY", str(yearly_contribs), "#38BDF8", "pulse"),
        ("ACTIVE SINCE", member_since, "#F59E0B", "clock"),
    ]

    tile_svg = []
    for idx, (label, value, color, icon_key) in enumerate(tiles):
        col = idx % 3
        row = idx // 3
        x = 20 + col * 155
        y = 54 + row * 68
        val_size = "17" if len(value) > 5 else "20"
        icon_markup = icon_paths[icon_key].format(c=color)
        tile_svg.append(
            f"""    <g transform="translate({x}, {y})">
      <rect x="0" y="0" width="145" height="58" rx="8" fill="#0D1322" stroke="#1E293B" stroke-width="1"/>
      <rect x="0" y="10" width="3" height="38" rx="1.5" fill="{color}"/>
      <text x="14" y="21" class="mono" font-size="9.5" font-weight="600" fill="#64748B" letter-spacing="0.7">{escape(label)}</text>
      <text x="14" y="45" class="sans" font-size="{val_size}" font-weight="800" fill="#F8FAFC">{escape(value)}</text>
      <g transform="translate(118, 30)" opacity="0.9">{icon_markup}</g>
    </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="495" height="225" viewBox="0 0 495 225" role="img" aria-label="Kovax00 Live GitHub Telemetry">
  <defs>
    <linearGradient id="sBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070A12"/>
      <stop offset="100%" stop-color="#0C111E"/>
    </linearGradient>
    <linearGradient id="sBorder" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FF2A55" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#1E293B" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="#00E5FF" stop-opacity="0.55"/>
    </linearGradient>
    <clipPath id="sClip">
      <rect x="1.5" y="1.5" width="492" height="222" rx="12"/>
    </clipPath>
  </defs>
  <style>
    .mono {{ font-family: 'JetBrains Mono', ui-monospace, 'Cascadia Code', 'Fira Code', Consolas, monospace; }}
    .sans {{ font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }}
    @keyframes blink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    .live {{ animation: blink 2.2s ease-in-out infinite; }}
  </style>
  <g clip-path="url(#sClip)">
    <rect x="0" y="0" width="495" height="225" fill="url(#sBg)"/>
    <rect x="0" y="0" width="495" height="38" fill="#0A0F1C"/>
    <line x1="0" y1="38" x2="495" y2="38" stroke="#1E293B" stroke-width="1"/>
    <text x="20" y="23" class="mono" font-size="11.5" font-weight="700" fill="#FF2A55" letter-spacing="1">// LIVE GITHUB TELEMETRY</text>
    <circle class="live" cx="412" cy="19" r="3.5" fill="#10B981"/>
    <text x="422" y="23" class="mono" font-size="10" font-weight="600" fill="#94A3B8">SYNCED</text>

{chr(10).join(tile_svg)}

    <line x1="20" y1="196" x2="475" y2="196" stroke="#1E293B" stroke-width="1"/>
    <text x="20" y="213" class="mono" font-size="9.8" fill="#64748B">github.com/{escape(USERNAME)}</text>
    <text x="475" y="213" text-anchor="end" class="mono" font-size="9.8" fill="#64748B">Updated {escape(updated_str)}</text>
  </g>
  <rect x="1.5" y="1.5" width="492" height="222" rx="12" fill="none" stroke="url(#sBorder)" stroke-width="1.3"/>
</svg>
"""


def render_languages_svg(user: dict, updated_str: str) -> str:
    repos = [
        r for r in user["repositories"]["nodes"]
        if not r["isFork"] and r["name"].lower() != USERNAME.lower()
    ]
    lang_bytes: dict[str, int] = {}
    lang_repos: dict[str, int] = {}
    lang_fallback_color: dict[str, str] = {}

    for repo in repos:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            size = edge["size"]
            lang_bytes[name] = lang_bytes.get(name, 0) + size
            lang_repos[name] = lang_repos.get(name, 0) + 1
            if edge["node"].get("color"):
                lang_fallback_color[name] = edge["node"]["color"]

    total_bytes = sum(lang_bytes.values()) or 1
    sorted_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)[:6]

    # Build proportional bar segments with a minimum visible width for readability
    bar_width = 455.0
    raw_widths = [(name, (size / total_bytes) * bar_width) for name, size in sorted_langs]
    min_seg = 10.0
    adjusted = []
    deficit = 0.0
    for name, w in raw_widths:
        if w < min_seg:
            deficit += min_seg - w
            adjusted.append([name, min_seg])
        else:
            adjusted.append([name, w])
    if deficit > 0 and adjusted:
        largest = max(adjusted, key=lambda item: item[1])
        largest[1] = max(min_seg, largest[1] - deficit)

    bar_rects = []
    cur_x = 0.0
    for name, w in adjusted:
        color = LANG_COLORS.get(name, lang_fallback_color.get(name, "#94A3B8"))
        bar_rects.append(
            f'      <rect x="{cur_x:.1f}" y="0" width="{w + 0.5:.1f}" height="12" fill="{color}"/>'
        )
        cur_x += w

    rows_svg = []
    for idx, (name, size) in enumerate(sorted_langs):
        col = idx % 2
        row = idx // 2
        x = 20 + col * 234
        y = 92 + row * 33
        pct = (size / total_bytes) * 100.0
        rcount = lang_repos[name]
        rlabel = "1 repo" if rcount == 1 else f"{rcount} repos"
        color = LANG_COLORS.get(name, lang_fallback_color.get(name, "#94A3B8"))
        rows_svg.append(
            f"""    <g transform="translate({x}, {y})">
      <rect x="0" y="0" width="221" height="25" rx="6" fill="#0D1322" stroke="#1E293B" stroke-width="0.9"/>
      <circle cx="13" cy="12.5" r="4.2" fill="{color}"/>
      <text x="24" y="16.5" class="sans" font-size="11.5" font-weight="600" fill="#F1F5F9">{escape(name)}</text>
      <text x="210" y="16.5" text-anchor="end" class="mono" font-size="10.2" fill="#94A3B8"><tspan fill="#E2E8F0" font-weight="600">{pct:.1f}%</tspan> · {rlabel}</text>
    </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="495" height="225" viewBox="0 0 495 225" role="img" aria-label="Kovax00 Codebase Language Breakdown">
  <defs>
    <linearGradient id="lBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070A12"/>
      <stop offset="100%" stop-color="#0C111E"/>
    </linearGradient>
    <linearGradient id="lBorder" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00E5FF" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#1E293B" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="#FF2A55" stop-opacity="0.55"/>
    </linearGradient>
    <clipPath id="lClip">
      <rect x="1.5" y="1.5" width="492" height="222" rx="12"/>
    </clipPath>
    <clipPath id="barClip">
      <rect x="0" y="0" width="455" height="12" rx="6"/>
    </clipPath>
  </defs>
  <style>
    .mono {{ font-family: 'JetBrains Mono', ui-monospace, 'Cascadia Code', 'Fira Code', Consolas, monospace; }}
    .sans {{ font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }}
  </style>
  <g clip-path="url(#lClip)">
    <rect x="0" y="0" width="495" height="225" fill="url(#lBg)"/>
    <rect x="0" y="0" width="495" height="38" fill="#0A0F1C"/>
    <line x1="0" y1="38" x2="495" y2="38" stroke="#1E293B" stroke-width="1"/>
    <text x="20" y="23" class="mono" font-size="11.5" font-weight="700" fill="#00E5FF" letter-spacing="1">// CODEBASE DISTRIBUTION</text>
    <text x="475" y="23" text-anchor="end" class="mono" font-size="10" fill="#64748B">ORIGINAL REPOS</text>

    <!-- Segmented Language Bar -->
    <g transform="translate(20, 58)">
      <rect x="0" y="0" width="455" height="12" rx="6" fill="#1E293B"/>
      <g clip-path="url(#barClip)">
{chr(10).join(bar_rects)}
      </g>
    </g>

    <!-- Language Breakdown Pills -->
{chr(10).join(rows_svg)}

    <line x1="20" y1="196" x2="475" y2="196" stroke="#1E293B" stroke-width="1"/>
    <text x="20" y="213" class="mono" font-size="9.8" fill="#64748B">Analyzed across {len(repos)} original public repos</text>
    <text x="475" y="213" text-anchor="end" class="mono" font-size="9.8" fill="#64748B">Total {format_size(total_bytes)}</text>
  </g>
  <rect x="1.5" y="1.5" width="492" height="222" rx="12" fill="none" stroke="url(#lBorder)" stroke-width="1.3"/>
</svg>
"""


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
    updated_str = datetime.now(timezone.utc).strftime("%Y-%m-%d UTC")
    os.makedirs(OUT_DIR, exist_ok=True)

    stats_path = os.path.join(OUT_DIR, "stats-card.svg")
    langs_path = os.path.join(OUT_DIR, "languages-card.svg")

    with open(stats_path, "w", encoding="utf-8") as f:
        f.write(render_stats_svg(user, updated_str))
    with open(langs_path, "w", encoding="utf-8") as f:
        f.write(render_languages_svg(user, updated_str))

    print(f"Generated {stats_path} and {langs_path} for {USERNAME}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
