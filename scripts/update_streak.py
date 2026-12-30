"""Fetch GitHub contribution calendar for wcx1208 and render day/night Streak SVGs (stdlib only)."""

from __future__ import annotations

import datetime as dt
import html
import json
import math
import os
import subprocess
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"

SERIF = "Georgia, Palatino Linotype, Book Antiqua, Times New Roman, serif"
SANS = "Segoe UI, -apple-system, BlinkMacSystemFont, Helvetica Neue, Arial, sans-serif"

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
  }
}
""".strip()


def fetch_calendar(login: str) -> dict:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": login}}).encode("utf-8")
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=payload,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "User-Agent": f"{login}-profile-streak",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    else:
        proc = subprocess.run(
            ["gh", "api", "graphql", "-f", f"query={GRAPHQL_QUERY}", "-f", f"login={login}"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        data = json.loads(proc.stdout)

    if data.get("errors"):
        raise RuntimeError(f"GitHub GraphQL errors: {data['errors']}")

    user = (data.get("data") or {}).get("user")
    if not user:
        raise RuntimeError(f"GitHub user not found: {login}")
    return user["contributionsCollection"]["contributionCalendar"]


def format_date(d: dt.date, include_year: bool = True) -> str:
    month = d.strftime("%b")
    return f"{month} {d.day}, {d.year}" if include_year else f"{month} {d.day}"


def format_range(start: dt.date | None, end: dt.date | None) -> str:
    if start is None or end is None:
        return "No activity yet"
    if start == end:
        return format_date(start, include_year=True)
    if start.year == end.year:
        return f"{format_date(start, include_year=False)} - {format_date(end, include_year=True)}"
    return f"{format_date(start, include_year=True)} - {format_date(end, include_year=True)}"


def compute_stats(calendar: dict) -> dict:
    days: list[tuple[dt.date, int]] = []
    for week in calendar.get("weeks", []):
        for day in week.get("contributionDays", []):
            d = dt.date.fromisoformat(day["date"])
            c = int(day["contributionCount"])
            days.append((d, c))
    days.sort(key=lambda item: item[0])

    if not days:
        return {
            "total": 0,
            "total_range": "Past year",
            "current": 0,
            "current_range": "No active streak",
            "longest": 0,
            "longest_range": "No activity yet",
        }

    total = int(calendar.get("totalContributions", sum(c for _, c in days)))
    total_range = format_range(days[0][0], days[-1][0])

    # Standard GitHub Streak rule: if today has 0 contributions but yesterday > 0, count through yesterday.
    anchor = len(days) - 1
    if days[anchor][1] == 0 and anchor > 0 and days[anchor - 1][1] > 0:
        anchor -= 1

    if days[anchor][1] > 0:
        cur_start = anchor
        while cur_start > 0 and days[cur_start - 1][1] > 0:
            cur_start -= 1
        current = anchor - cur_start + 1
        current_range = format_range(days[cur_start][0], days[anchor][0])
    else:
        current = 0
        current_range = "No active streak"

    best_len = 0
    best_start: dt.date | None = None
    best_end: dt.date | None = None
    run_len = 0
    run_start: dt.date | None = None
    for d, c in days:
        if c > 0:
            if run_len == 0:
                run_start = d
            run_len += 1
            if run_len >= best_len:
                best_len = run_len
                best_start = run_start
                best_end = d
        else:
            run_len = 0
            run_start = None

    return {
        "total": total,
        "total_range": total_range,
        "current": current,
        "current_range": current_range,
        "longest": best_len,
        "longest_range": format_range(best_start, best_end),
    }


def build_streak_svg(stats: dict, dark: bool) -> str:
    if dark:
        card_bg = "#161B22"
        border = "#2B3442"
        divider = "#263040"
        num_main = "#E6EDF3"
        num_accent = "#F28B66"
        label_main = "#C9D1D9"
        label_accent = "#F08A68"
        date_c = "#8B949E"
        ring_track = "#273142"
        ring_a = "#F28B66"
        ring_b = "#F3C677"
        orbit_c = "#7FA8D4"
        sage_c = "#7CA872"
        glow_op = "0.14"
        tick_c = "#4B5565"
    else:
        card_bg = "#FFFDF9"
        border = "#EDE4DA"
        divider = "#EFE5DA"
        num_main = "#1F2328"
        num_accent = "#D95D39"
        label_main = "#424A53"
        label_accent = "#D95D39"
        date_c = "#7D8590"
        ring_track = "#F3E8DF"
        ring_a = "#D95D39"
        ring_b = "#E5A952"
        orbit_c = "#5B889E"
        sage_c = "#6B945E"
        glow_op = "0.12"
        tick_c = "#D6C8B9"

    r = 35.0
    circumference = 2.0 * math.pi * r
    denom = max(stats["longest"], 7)
    frac = 0.0 if stats["current"] == 0 else min(1.0, max(0.18, stats["current"] / denom))
    dash_filled = circumference * frac
    dash_gap = max(0.0, circumference - dash_filled)

    total_str = f"{stats['total']:,}"
    current_str = f"{stats['current']:,}"
    longest_str = f"{stats['longest']:,}"
    total_range = html.escape(stats["total_range"])
    current_range = html.escape(stats["current_range"])
    longest_range = html.escape(stats["longest_range"])

    suffix = "night" if dark else "day"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 495 180" width="495" height="180" '
        f'font-family="{SANS}" role="img" aria-label="GitHub contribution streak statistics">\n'
        f'  <title>GitHub Contribution Streak</title>\n'
        f'  <defs>\n'
        f'    <linearGradient id="ring-grad-{suffix}" x1="0%" y1="0%" x2="100%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="{ring_a}"/>\n'
        f'      <stop offset="100%" stop-color="{ring_b}"/>\n'
        f'    </linearGradient>\n'
        f'    <radialGradient id="ring-glow-{suffix}" cx="50%" cy="42%" r="34%">\n'
        f'      <stop offset="0%" stop-color="{ring_a}" stop-opacity="{glow_op}"/>\n'
        f'      <stop offset="100%" stop-color="{card_bg}" stop-opacity="0"/>\n'
        f'    </radialGradient>\n'
        f'  </defs>\n'
        f'\n'
        f'  <rect x="1" y="1" width="493" height="178" rx="14" fill="{card_bg}" stroke="{border}" stroke-width="1.2"/>\n'
        f'  <rect x="2" y="2" width="491" height="176" rx="13" fill="url(#ring-glow-{suffix})"/>\n'
        f'\n'
        f'  <!-- Subtle astrolabe corner ticks -->\n'
        f'  <g stroke="{tick_c}" stroke-width="1" stroke-linecap="round" stroke-opacity="0.7">\n'
        f'    <path d="M 14 20 H 22 M 18 16 V 24"/>\n'
        f'    <path d="M 473 20 H 481 M 477 16 V 24"/>\n'
        f'    <path d="M 14 160 H 22 M 18 156 V 164"/>\n'
        f'    <path d="M 473 160 H 481 M 477 156 V 164"/>\n'
        f'  </g>\n'
        f'\n'
        f'  <!-- Column dividers -->\n'
        f'  <line x1="165" y1="32" x2="165" y2="148" stroke="{divider}" stroke-width="1"/>\n'
        f'  <line x1="330" y1="32" x2="330" y2="148" stroke="{divider}" stroke-width="1"/>\n'
        f'\n'
        f'  <!-- Left: Total Contributions -->\n'
        f'  <g text-anchor="middle">\n'
        f'    <text x="83" y="83" font-family="{SERIF}" font-size="30" font-weight="700" fill="{num_main}">{total_str}</text>\n'
        f'    <text x="83" y="114" font-size="12.5" font-weight="600" fill="{label_main}">Total Contributions</text>\n'
        f'    <text x="83" y="138" font-size="10.5" fill="{date_c}">{total_range}</text>\n'
        f'  </g>\n'
        f'\n'
        f'  <!-- Center: Current Streak Ring -->\n'
        f'  <g>\n'
        f'    <circle cx="247.5" cy="72" r="42.5" fill="none" stroke="{orbit_c}" stroke-width="0.9" stroke-opacity="0.32" stroke-dasharray="3 4"/>\n'
        f'    <circle cx="247.5" cy="72" r="{r:.1f}" fill="none" stroke="{ring_track}" stroke-width="4.6"/>\n'
        f'    <circle cx="247.5" cy="72" r="{r:.1f}" fill="none" stroke="url(#ring-grad-{suffix})" stroke-width="4.6" stroke-linecap="round"\n'
        f'            stroke-dasharray="{dash_filled:.2f} {dash_gap:.2f}" transform="rotate(-90 247.5 72)"/>\n'
        f'    <!-- Top 4-petal botanical star-bloom crown -->\n'
        f'    <g transform="translate(247.5, 30)">\n'
        f'      <circle cx="0" cy="0" r="10.5" fill="{card_bg}"/>\n'
        f'      <ellipse cx="0" cy="-4.6" rx="2.0" ry="3.2" fill="{ring_a}"/>\n'
        f'      <ellipse cx="4.6" cy="0" rx="3.2" ry="2.0" fill="{ring_a}"/>\n'
        f'      <ellipse cx="0" cy="4.6" rx="2.0" ry="3.2" fill="{ring_a}"/>\n'
        f'      <ellipse cx="-4.6" cy="0" rx="3.2" ry="2.0" fill="{ring_a}"/>\n'
        f'      <circle cx="3.2" cy="-3.2" r="1.1" fill="{sage_c}"/>\n'
        f'      <circle cx="-3.2" cy="-3.2" r="1.1" fill="{sage_c}"/>\n'
        f'      <circle cx="0" cy="0" r="2.2" fill="{ring_b}"/>\n'
        f'    </g>\n'
        f'    <text x="247.5" y="82" text-anchor="middle" font-family="{SERIF}" font-size="28" font-weight="700" fill="{num_accent}">{current_str}</text>\n'
        f'    <text x="247.5" y="135" text-anchor="middle" font-size="13" font-weight="700" fill="{label_accent}">Current Streak</text>\n'
        f'    <text x="247.5" y="155" text-anchor="middle" font-size="10.5" fill="{date_c}">{current_range}</text>\n'
        f'  </g>\n'
        f'\n'
        f'  <!-- Right: Longest Streak -->\n'
        f'  <g text-anchor="middle">\n'
        f'    <text x="412" y="83" font-family="{SERIF}" font-size="30" font-weight="700" fill="{num_main}">{longest_str}</text>\n'
        f'    <text x="412" y="114" font-size="12.5" font-weight="600" fill="{label_main}">Longest Streak</text>\n'
        f'    <text x="412" y="138" font-size="10.5" fill="{date_c}">{longest_range}</text>\n'
        f'  </g>\n'
        f'</svg>\n'
    )


def main() -> None:
    login = os.environ.get("GITHUB_USER", "wcx1208").strip() or "wcx1208"
    calendar = fetch_calendar(login)
    stats = compute_stats(calendar)

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    day_svg = build_streak_svg(stats, dark=False)
    night_svg = build_streak_svg(stats, dark=True)

    ET.fromstring(day_svg)
    ET.fromstring(night_svg)

    (ASSETS_DIR / "streak-day.svg").write_text(day_svg, encoding="utf-8", newline="\n")
    (ASSETS_DIR / "streak-night.svg").write_text(night_svg, encoding="utf-8", newline="\n")

    print(
        f"Updated streak SVGs for {login}: "
        f"total={stats['total']} ({stats['total_range']}), "
        f"current={stats['current']} ({stats['current_range']}), "
        f"longest={stats['longest']} ({stats['longest_range']})"
    )


if __name__ == "__main__":
    main()
