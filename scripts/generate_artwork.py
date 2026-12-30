"""Generate original day/night hero banners, 6 dual-theme project cards, and day/night footers for wcx1208."""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"
CARDS_DIR = ASSETS_DIR / "cards"

SERIF = "Georgia, Palatino Linotype, Book Antiqua, Times New Roman, serif"
SANS = "Segoe UI, -apple-system, BlinkMacSystemFont, Helvetica Neue, Arial, sans-serif"
CJK = "PingFang SC, Microsoft YaHei, Noto Sans CJK SC, Segoe UI, sans-serif"
MONO = "Cascadia Mono, SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"


def build_hero(dark: bool) -> str:
    if dark:
        bg = "#0D1117"
        glow_center = "#1A2233"
        glow_warm = "#E37B5B"
        glow_cool = "#5B8EC9"
        title_color = "#F08A68"
        sub_color = "#9BA5B4"
        cjk_color = "#7D8590"
        orbit_primary = "#7FA8D4"
        orbit_secondary = "#E37B5B"
        stem_color = "#7CA872"
        petal_a = "#E88464"
        petal_b = "#F2A87A"
        petal_center = "#F8D29B"
        horizon_color = "#252C38"
        wave_a = "#6E9ED2"
        wave_b = "#E88464"
        celestial = """
    <!-- Crescent moon & quiet evening stars -->
    <g transform="translate(808, 46)">
      <circle cx="0" cy="0" r="24" fill="#F2C879" fill-opacity="0.09"/>
      <path d="M 4 -12 A 13 13 0 1 0 11 9 A 10 10 0 1 1 4 -12 Z" fill="#F3CE85" fill-opacity="0.92"/>
      <circle cx="-28" cy="-8" r="1.4" fill="#CBD5E1" fill-opacity="0.72">
        <animate attributeName="opacity" values="0.35;0.95;0.35" dur="4.2s" repeatCount="indefinite"/>
      </circle>
      <circle cx="26" cy="14" r="1.2" fill="#F3CE85" fill-opacity="0.78">
        <animate attributeName="opacity" values="0.4;1;0.4" dur="5.1s" repeatCount="indefinite"/>
      </circle>
      <circle cx="-48" cy="18" r="1.0" fill="#93C5FD" fill-opacity="0.62"/>
      <circle cx="-690" cy="6" r="1.3" fill="#CBD5E1" fill-opacity="0.65">
        <animate attributeName="opacity" values="0.3;0.85;0.3" dur="4.8s" repeatCount="indefinite"/>
      </circle>
      <circle cx="-742" cy="-12" r="1.1" fill="#F3CE85" fill-opacity="0.7"/>
    </g>"""
        spark_opacity = "0.75"
    else:
        bg = "#FFFFFF"
        glow_center = "#FFF7F1"
        glow_warm = "#F4A27E"
        glow_cool = "#8EB8A5"
        title_color = "#D9613C"
        sub_color = "#6E7681"
        cjk_color = "#8B949E"
        orbit_primary = "#5B889E"
        orbit_secondary = "#E07A52"
        stem_color = "#779F69"
        petal_a = "#E57A57"
        petal_b = "#F3A982"
        petal_center = "#F8D498"
        horizon_color = "#F2E6DC"
        wave_a = "#5B889E"
        wave_b = "#E07A52"
        celestial = """
    <!-- Soft morning sun -->
    <g transform="translate(814, 48)">
      <circle cx="0" cy="0" r="24" fill="#F6C87A" fill-opacity="0.16"/>
      <circle cx="0" cy="0" r="11" fill="#F4C26B" fill-opacity="0.88"/>
      <g stroke="#F4C26B" stroke-width="1.6" stroke-linecap="round" stroke-opacity="0.72">
        <line x1="0" y1="-19" x2="0" y2="-15"/>
        <line x1="0" y1="15" x2="0" y2="19"/>
        <line x1="-19" y1="0" x2="-15" y2="0"/>
        <line x1="15" y1="0" x2="19" y2="0"/>
        <line x1="-13.4" y1="-13.4" x2="-10.6" y2="-10.6"/>
        <line x1="10.6" y1="10.6" x2="13.4" y2="13.4"/>
        <line x1="13.4" y1="-13.4" x2="10.6" y2="-10.6"/>
        <line x1="-10.6" y1="10.6" x2="-13.4" y2="13.4"/>
      </g>
    </g>"""
        spark_opacity = "0.62"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 264" width="900" height="264" role="img" aria-labelledby="hero-title hero-desc">
  <title id="hero-title">wcx1208</title>
  <desc id="hero-desc">Offline-first apps, rigorous tooling, and code-driven visualization.</desc>
  <defs>
    <radialGradient id="soft-wash" cx="50%" cy="54%" r="54%">
      <stop offset="0%" stop-color="{glow_center}" stop-opacity="0.95"/>
      <stop offset="72%" stop-color="{bg}" stop-opacity="0.98"/>
      <stop offset="100%" stop-color="{bg}" stop-opacity="1"/>
    </radialGradient>
    <radialGradient id="left-aura" cx="16%" cy="62%" r="24%">
      <stop offset="0%" stop-color="{glow_warm}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{bg}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="right-aura" cx="84%" cy="60%" r="24%">
      <stop offset="0%" stop-color="{glow_cool}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{bg}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="horizon-grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{bg}" stop-opacity="0"/>
      <stop offset="16%" stop-color="{horizon_color}" stop-opacity="0.95"/>
      <stop offset="50%" stop-color="{horizon_color}" stop-opacity="0.65"/>
      <stop offset="84%" stop-color="{horizon_color}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{bg}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="wave-grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{wave_a}" stop-opacity="0"/>
      <stop offset="20%" stop-color="{wave_a}" stop-opacity="0.52"/>
      <stop offset="50%" stop-color="{wave_b}" stop-opacity="0.62"/>
      <stop offset="80%" stop-color="{wave_a}" stop-opacity="0.52"/>
      <stop offset="100%" stop-color="{wave_b}" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <!-- Seamless canvas matching GitHub page background -->
  <rect x="0" y="0" width="900" height="264" fill="{bg}"/>
  <rect x="0" y="0" width="900" height="264" fill="url(#soft-wash)"/>
  <rect x="0" y="0" width="900" height="264" fill="url(#left-aura)"/>
  <rect x="0" y="0" width="900" height="264" fill="url(#right-aura)"/>
  {celestial}

  <!-- Subtle drafting horizon and gentle Doppler harmonic ribbon -->
  <path d="M 48 238 Q 450 229 852 238" fill="none" stroke="url(#horizon-grad)" stroke-width="5" stroke-linecap="round"/>
  <path d="M 278 235 C 314 221, 344 247, 382 234 C 420 221, 456 247, 500 234 C 546 221, 588 245, 628 235"
        fill="none" stroke="url(#wave-grad)" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="4 4"/>

  <!-- LEFT ORIGINAL ILLUSTRATION: Celestial Astrolabe & Botanical Sprigs -->
  <g transform="translate(148, 152)">
    <!-- Soft inclined orbital arcs -->
    <circle cx="0" cy="-14" r="64" fill="none" stroke="{orbit_primary}" stroke-width="1.05" stroke-opacity="0.28" stroke-dasharray="3 5"/>
    <ellipse cx="0" cy="-14" rx="76" ry="26" transform="rotate(-22 0 -14)" fill="none" stroke="{orbit_secondary}" stroke-width="1.25" stroke-opacity="0.46"/>
    <ellipse cx="0" cy="-14" rx="68" ry="22" transform="rotate(28 0 -14)" fill="none" stroke="{orbit_primary}" stroke-width="1.05" stroke-opacity="0.38"/>

    <!-- Botanical stems growing upward through the compass -->
    <path d="M -8 86 Q -14 36 -4 -14" fill="none" stroke="{stem_color}" stroke-width="2.1" stroke-linecap="round"/>
    <path d="M -46 86 Q -52 54 -44 24" fill="none" stroke="{stem_color}" stroke-width="1.7" stroke-linecap="round"/>
    <path d="M 38 86 Q 42 58 34 32" fill="none" stroke="{stem_color}" stroke-width="1.5" stroke-linecap="round" stroke-opacity="0.82"/>

    <!-- Delicate leaves -->
    <path d="M -11 52 C -28 45 -31 32 -16 33 C -12 39 -11 46 -11 52 Z" fill="{stem_color}" fill-opacity="0.65"/>
    <path d="M -8 34 C 10 24 14 14 -1 16 C -6 22 -8 28 -8 34 Z" fill="{stem_color}" fill-opacity="0.58"/>
    <path d="M -47 64 C -60 59 -62 49 -50 51 Z" fill="{stem_color}" fill-opacity="0.55"/>

    <!-- Main geometric star-bloom (8-petal compass blossom) -->
    <g transform="translate(-4, -14)">
      <ellipse cx="0" cy="-18" rx="6.5" ry="13.5" fill="{petal_a}" fill-opacity="0.85"/>
      <ellipse cx="18" cy="0" rx="13.5" ry="6.5" fill="{petal_a}" fill-opacity="0.85"/>
      <ellipse cx="0" cy="18" rx="6.5" ry="13.5" fill="{petal_a}" fill-opacity="0.85"/>
      <ellipse cx="-18" cy="0" rx="13.5" ry="6.5" fill="{petal_a}" fill-opacity="0.85"/>
      <ellipse cx="0" cy="-16" rx="5.2" ry="11.5" transform="rotate(45)" fill="{petal_b}" fill-opacity="0.72"/>
      <ellipse cx="0" cy="-16" rx="5.2" ry="11.5" transform="rotate(135)" fill="{petal_b}" fill-opacity="0.72"/>
      <ellipse cx="0" cy="-16" rx="5.2" ry="11.5" transform="rotate(225)" fill="{petal_b}" fill-opacity="0.72"/>
      <ellipse cx="0" cy="-16" rx="5.2" ry="11.5" transform="rotate(315)" fill="{petal_b}" fill-opacity="0.72"/>
      <circle cx="0" cy="0" r="7.5" fill="{petal_center}"/>
      <circle cx="0" cy="0" r="3.4" fill="{title_color}"/>
    </g>

    <!-- Secondary smaller companion bloom -->
    <g transform="translate(-44, 24) scale(0.56)">
      <ellipse cx="0" cy="-17" rx="6.5" ry="13" fill="{petal_b}" fill-opacity="0.88"/>
      <ellipse cx="17" cy="0" rx="13" ry="6.5" fill="{petal_b}" fill-opacity="0.88"/>
      <ellipse cx="0" cy="17" rx="6.5" ry="13" fill="{petal_b}" fill-opacity="0.88"/>
      <ellipse cx="-17" cy="0" rx="13" ry="6.5" fill="{petal_b}" fill-opacity="0.88"/>
      <circle cx="0" cy="0" r="7" fill="{petal_center}"/>
      <circle cx="0" cy="0" r="3" fill="{title_color}"/>
    </g>

    <!-- Orbiting satellite nodes -->
    <circle cx="54" cy="-42" r="3.6" fill="{orbit_primary}"/>
    <circle cx="54" cy="-42" r="7.5" fill="{orbit_primary}" fill-opacity="0.18"/>
    <circle cx="-62" cy="-28" r="2.8" fill="{orbit_secondary}"/>
  </g>

  <!-- RIGHT ORIGINAL ILLUSTRATION: Precision Prism, Harmonic Arcs & Botanical Symmetry -->
  <g transform="translate(748, 152)">
    <!-- Soft symmetrical orbital arcs -->
    <circle cx="0" cy="-14" r="64" fill="none" stroke="{orbit_primary}" stroke-width="1.05" stroke-opacity="0.28" stroke-dasharray="3 5"/>
    <ellipse cx="0" cy="-14" rx="76" ry="26" transform="rotate(22 0 -14)" fill="none" stroke="{orbit_secondary}" stroke-width="1.25" stroke-opacity="0.46"/>
    <ellipse cx="0" cy="-14" rx="68" ry="22" transform="rotate(-28 0 -14)" fill="none" stroke="{orbit_primary}" stroke-width="1.05" stroke-opacity="0.38"/>

    <!-- Botanical stems -->
    <path d="M 8 86 Q 14 36 4 -14" fill="none" stroke="{stem_color}" stroke-width="2.1" stroke-linecap="round"/>
    <path d="M 46 86 Q 52 54 44 24" fill="none" stroke="{stem_color}" stroke-width="1.7" stroke-linecap="round"/>
    <path d="M -38 86 Q -42 58 -34 32" fill="none" stroke="{stem_color}" stroke-width="1.5" stroke-linecap="round" stroke-opacity="0.82"/>

    <!-- Delicate leaves -->
    <path d="M 11 52 C 28 45 31 32 16 33 C 12 39 11 46 11 52 Z" fill="{stem_color}" fill-opacity="0.65"/>
    <path d="M 8 34 C -10 24 -14 14 1 16 C 6 22 8 28 8 34 Z" fill="{stem_color}" fill-opacity="0.58"/>
    <path d="M 47 64 C 60 59 62 49 50 51 Z" fill="{stem_color}" fill-opacity="0.55"/>

    <!-- Symmetrical compass blossom -->
    <g transform="translate(4, -14)">
      <ellipse cx="0" cy="-18" rx="6.5" ry="13.5" fill="{petal_a}" fill-opacity="0.85"/>
      <ellipse cx="18" cy="0" rx="13.5" ry="6.5" fill="{petal_a}" fill-opacity="0.85"/>
      <ellipse cx="0" cy="18" rx="6.5" ry="13.5" fill="{petal_a}" fill-opacity="0.85"/>
      <ellipse cx="-18" cy="0" rx="13.5" ry="6.5" fill="{petal_a}" fill-opacity="0.85"/>
      <ellipse cx="0" cy="-16" rx="5.2" ry="11.5" transform="rotate(45)" fill="{petal_b}" fill-opacity="0.72"/>
      <ellipse cx="0" cy="-16" rx="5.2" ry="11.5" transform="rotate(135)" fill="{petal_b}" fill-opacity="0.72"/>
      <ellipse cx="0" cy="-16" rx="5.2" ry="11.5" transform="rotate(225)" fill="{petal_b}" fill-opacity="0.72"/>
      <ellipse cx="0" cy="-16" rx="5.2" ry="11.5" transform="rotate(315)" fill="{petal_b}" fill-opacity="0.72"/>
      <circle cx="0" cy="0" r="7.5" fill="{petal_center}"/>
      <circle cx="0" cy="0" r="3.4" fill="{title_color}"/>
    </g>

    <!-- Companion smaller bloom -->
    <g transform="translate(44, 24) scale(0.56)">
      <ellipse cx="0" cy="-17" rx="6.5" ry="13" fill="{petal_b}" fill-opacity="0.88"/>
      <ellipse cx="17" cy="0" rx="13" ry="6.5" fill="{petal_b}" fill-opacity="0.88"/>
      <ellipse cx="0" cy="17" rx="6.5" ry="13" fill="{petal_b}" fill-opacity="0.88"/>
      <ellipse cx="-17" cy="0" rx="13" ry="6.5" fill="{petal_b}" fill-opacity="0.88"/>
      <circle cx="0" cy="0" r="7" fill="{petal_center}"/>
      <circle cx="0" cy="0" r="3" fill="{title_color}"/>
    </g>

    <!-- Orbiting satellite nodes -->
    <circle cx="-54" cy="-42" r="3.6" fill="{orbit_primary}"/>
    <circle cx="-54" cy="-42" r="7.5" fill="{orbit_primary}" fill-opacity="0.18"/>
    <circle cx="62" cy="-28" r="2.8" fill="{orbit_secondary}"/>
  </g>

  <!-- Gentle floating petals / motes in open space -->
  <g opacity="{spark_opacity}">
    <ellipse cx="322" cy="96" rx="4.2" ry="1.8" transform="rotate(-24 322 96)" fill="{petal_b}"/>
    <ellipse cx="584" cy="166" rx="3.8" ry="1.6" transform="rotate(28 584 166)" fill="{petal_b}"/>
    <circle cx="338" cy="178" r="2.0" fill="{orbit_primary}" fill-opacity="0.6"/>
    <circle cx="572" cy="92" r="1.8" fill="{stem_color}" fill-opacity="0.65"/>
  </g>

  <!-- CENTER TYPOGRAPHY (airy, quiet, unmistakable) -->
  <g text-anchor="middle">
    <text x="450" y="132" font-family="{SERIF}" font-size="44" font-weight="700" letter-spacing="1.2" fill="{title_color}">wcx1208</text>
    <text x="450" y="162" font-family="{SERIF}" font-size="14.5" font-style="italic" letter-spacing="0.4" fill="{sub_color}">Quiet offline tools, rigorous systems &amp; code-driven worlds.</text>
    <line x1="418" y1="178" x2="482" y2="178" stroke="{orbit_secondary}" stroke-width="1.3" stroke-opacity="0.55" stroke-linecap="round"/>
    <text x="450" y="198" font-family="{CJK}" font-size="12.5" letter-spacing="1.4" fill="{cjk_color}">离线工具 · 学术工程 · 科学可视化</text>
  </g>
</svg>
"""


def build_footer(dark: bool) -> str:
    if dark:
        bg = "#0D1117"
        line_c = "#262E3B"
        wave_a = "#6E9ED2"
        wave_b = "#E88464"
        stem = "#7CA872"
        petal = "#E88464"
        pelican = "#CBD5E1"
        beak = "#F2A87A"
        text_c = "#7D8590"
        star_c = "#F3CE85"
    else:
        bg = "#FFFFFF"
        line_c = "#EFE3D8"
        wave_a = "#5B889E"
        wave_b = "#E07A52"
        stem = "#779F69"
        petal = "#E57A57"
        pelican = "#57606A"
        beak = "#D9613C"
        text_c = "#8B949E"
        star_c = "#E5A952"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 124" width="900" height="124" role="img" aria-label="wcx1208 footer illustration">
  <defs>
    <linearGradient id="f-horizon" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{bg}" stop-opacity="0"/>
      <stop offset="12%" stop-color="{line_c}" stop-opacity="0.95"/>
      <stop offset="88%" stop-color="{line_c}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{bg}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="f-wave" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{wave_a}" stop-opacity="0"/>
      <stop offset="22%" stop-color="{wave_a}" stop-opacity="0.55"/>
      <stop offset="52%" stop-color="{wave_b}" stop-opacity="0.65"/>
      <stop offset="82%" stop-color="{wave_a}" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="{wave_b}" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <rect x="0" y="0" width="900" height="124" fill="{bg}"/>

  <!-- Gentle rolling horizon and subtle Doppler trail -->
  <path d="M 40 82 Q 450 74 860 82" fill="none" stroke="url(#f-horizon)" stroke-width="4" stroke-linecap="round"/>
  <path d="M 110 78 C 165 65, 220 90, 280 77 C 340 64, 400 88, 468 77 C 540 66, 616 88, 696 76 C 742 70, 774 74, 804 78"
        fill="none" stroke="url(#f-wave)" stroke-width="1.25" stroke-dasharray="3 4"/>

  <!-- Left botanical sprig -->
  <g transform="translate(96, 80)">
    <path d="M 0 0 Q -6 -22 -14 -36" fill="none" stroke="{stem}" stroke-width="1.6" stroke-linecap="round"/>
    <path d="M -5 -16 C -16 -20 -18 -29 -9 -28 Z" fill="{stem}" fill-opacity="0.65"/>
    <path d="M -9 -24 C 2 -29 5 -37 -4 -35 Z" fill="{stem}" fill-opacity="0.55"/>
    <circle cx="-14" cy="-37" r="3.4" fill="{petal}" fill-opacity="0.88"/>
    <circle cx="-14" cy="-37" r="1.4" fill="{star_c}"/>
  </g>

  <!-- Right botanical sprig + orbital star -->
  <g transform="translate(804, 80)">
    <path d="M 0 0 Q 6 -22 14 -36" fill="none" stroke="{stem}" stroke-width="1.6" stroke-linecap="round"/>
    <path d="M 5 -16 C 16 -20 18 -29 9 -28 Z" fill="{stem}" fill-opacity="0.65"/>
    <path d="M 9 -24 C -2 -29 -5 -37 4 -35 Z" fill="{stem}" fill-opacity="0.55"/>
    <circle cx="14" cy="-37" r="3.4" fill="{petal}" fill-opacity="0.88"/>
    <circle cx="14" cy="-37" r="1.4" fill="{star_c}"/>
  </g>

  <!-- Whimsical minimalist geometric pelican on a bicycle (homage to pelican-test) -->
  <g transform="translate(450, 72)">
    <!-- Wheels -->
    <circle cx="-14" cy="0" r="8.5" fill="none" stroke="{pelican}" stroke-width="1.4" stroke-opacity="0.82"/>
    <circle cx="14" cy="0" r="8.5" fill="none" stroke="{pelican}" stroke-width="1.4" stroke-opacity="0.82"/>
    <circle cx="-14" cy="0" r="1.4" fill="{wave_b}"/>
    <circle cx="14" cy="0" r="1.4" fill="{wave_b}"/>
    <!-- Frame -->
    <polyline points="-14,0 -2,-11 10,-11 14,0" fill="none" stroke="{pelican}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" stroke-opacity="0.85"/>
    <line x1="-2" y1="-11" x2="1" y2="0" stroke="{pelican}" stroke-width="1.2" stroke-opacity="0.8"/>
    <line x1="-14" y1="0" x2="1" y2="0" stroke="{pelican}" stroke-width="1.2" stroke-opacity="0.8"/>
    <path d="M 9 -14 H 14" stroke="{pelican}" stroke-width="1.4" stroke-linecap="round"/>
    <!-- Pelican silhouette -->
    <ellipse cx="-3" cy="-18" rx="8.5" ry="5.4" fill="{pelican}" fill-opacity="0.9"/>
    <path d="M 2 -21 Q 5 -28 9 -29" fill="none" stroke="{pelican}" stroke-width="2.6" stroke-linecap="round"/>
    <circle cx="10.2" cy="-29.5" r="3.4" fill="{pelican}"/>
    <!-- Signature pelican beak & pouch -->
    <path d="M 13 -30.5 L 24 -27.5 Q 18 -22.5 12.2 -26.5 Z" fill="{beak}"/>
    <circle cx="11.2" cy="-30.2" r="0.8" fill="{bg}"/>
    <!-- Tiny drifting notes / sparkles behind -->
    <circle cx="-36" cy="-18" r="1.7" fill="{star_c}" fill-opacity="0.8"/>
    <circle cx="-48" cy="-25" r="1.3" fill="{wave_a}" fill-opacity="0.7"/>
    <circle cx="38" cy="-24" r="1.5" fill="{wave_b}" fill-opacity="0.75"/>
  </g>

  <text x="450" y="109" text-anchor="middle" font-family="{SERIF}" font-size="12" font-style="italic" letter-spacing="0.4" fill="{text_c}">Built calmly · designed to stay useful offline</text>
</svg>
"""


PROJECTS = [
    {
        "slug": "antigravity-gpt-kit",
        "title": "antigravity-gpt-kit",
        "badge": "Windows Tooling",
        "accent": "#8286D4",
        "desc1": "Transactional cross-version patch helper, pluggable renderer",
        "desc2": "adapters & resilient wake-up lease companion for Antigravity.",
        "tags": ["Python", "Node.js", "PowerShell"],
        "icon": (
            '<circle cx="9" cy="9" r="2.4" fill="{c}"/>'
            '<ellipse cx="9" cy="9" rx="7.0" ry="3.0" transform="rotate(-28 9 9)" fill="none" stroke="{c}" stroke-width="1.5"/>'
            '<circle cx="14.2" cy="4.6" r="1.5" fill="{c}"/>'
        ),
    },
    {
        "slug": "academic-writing-kit",
        "title": "academic-writing-kit",
        "badge": "Research Workbench",
        "accent": "#D95D39",
        "desc1": "AI-native academic writing toolkit with local literature search,",
        "desc2": "quantitative result_id auditing, prose linting & journal plots.",
        "tags": ["Python", "Matplotlib", "LaTeX / DOCX"],
        "icon": (
            '<path d="M4.2 2.4 H11.2 L14.4 5.6 V15.6 H4.2 Z" fill="none" stroke="{c}" stroke-width="1.5" stroke-linejoin="round"/>'
            '<polyline points="11.0,2.4 11.0,5.8 14.4,5.8" fill="none" stroke="{c}" stroke-width="1.4" stroke-linejoin="round"/>'
            '<polyline points="6.6,10.2 8.4,12.0 11.8,8.4" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
        ),
    },
    {
        "slug": "cet6-words",
        "title": "cet6-words",
        "badge": "Web + Android APK",
        "accent": "#5596A8",
        "desc1": "Pure offline CET-6 vocabulary trainer with true FSRS-6,",
        "desc2": "6,081 bilingual examples & native audio in one unified base.",
        "tags": ["JavaScript", "Kotlin Compose", "FSRS-6"],
        "icon": (
            '<path d="M3.2 4.2 C5.6 3.4 7.6 3.8 9.0 4.8 C10.4 3.8 12.4 3.4 14.8 4.2 V14.0 C12.4 13.2 10.4 13.6 9.0 14.6 C7.6 13.6 5.6 13.2 3.2 14.0 Z" fill="none" stroke="{c}" stroke-width="1.5" stroke-linejoin="round"/>'
            '<line x1="9" y1="4.8" x2="9" y2="14.6" stroke="{c}" stroke-width="1.4"/>'
        ),
    },
    {
        "slug": "small-achievement",
        "title": "small-achievement",
        "badge": "PWA + Android APK",
        "accent": "#E07A52",
        "desc1": "Gentle offline-first micro-habit tracker, wall-clock Pomodoro",
        "desc2": "timer & mood journal with 100% local snapshot protection.",
        "tags": ["TypeScript", "React", "Capacitor"],
        "icon": (
            '<circle cx="9" cy="9.6" r="5.8" fill="{c}" fill-opacity="0.14" stroke="{c}" stroke-width="1.5"/>'
            '<path d="M9 3.8 C9.4 2.0 11.4 1.6 11.8 3.0 C10.6 3.6 9.8 3.8 9 3.8 Z" fill="{c}"/>'
            '<polyline points="6.6,9.8 8.3,11.5 11.6,8.0" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
        ),
    },
    {
        "slug": "stardust-ruler-beidou-doppler",
        "title": "stardust-ruler-beidou-doppler",
        "badge": "4K60 Visualization",
        "accent": "#6B945E",
        "desc1": "Code-driven 4K60 documentary film on the BeiDou-3 Doppler",
        "desc2": "Effect fusing Three.js simulations & Blender Cycles scenes.",
        "tags": ["Python", "Three.js", "Blender Cycles"],
        "icon": (
            '<circle cx="9" cy="9" r="3.4" fill="{c}" fill-opacity="0.22" stroke="{c}" stroke-width="1.4"/>'
            '<ellipse cx="9" cy="9" rx="7.2" ry="3.2" transform="rotate(-24 9 9)" fill="none" stroke="{c}" stroke-width="1.4"/>'
            '<circle cx="15.0" cy="6.2" r="1.4" fill="{c}"/>'
        ),
    },
    {
        "slug": "pelican-test",
        "title": "pelican-test",
        "badge": "Procedural Art",
        "accent": "#C48435",
        "desc1": "137-second procedural animation across 20 historical styles",
        "desc2": "with parametric IK rigging & synthesized Web Audio music.",
        "tags": ["p5.js", "JavaScript", "Web Audio"],
        "icon": (
            '<path d="M2.6 9.4 Q4.8 4.0 7.0 9.4 T11.4 9.4 T15.6 9.4" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>'
            '<circle cx="9.2" cy="5.0" r="1.4" fill="{c}"/>'
        ),
    },
]


def measure_pill_text(text: str, font_size: float = 10.5) -> float:
    return sum(0.64 if c.isupper() else (0.32 if c in "ijlI1./ " else 0.54) for c in text) * font_size


def build_card(proj: dict, dark: bool) -> str:
    accent = proj["accent"]
    if dark:
        card_bg = "#141A23"
        border = "#283140"
        title_c = "#E6EDF3"
        desc_c = "#9BA5B4"
        badge_bg_op = "0.16"
        tag_bg = "#1D2532"
        tag_stroke = "#303A4B"
        tag_text = "#B6C0CE"
        arrow_c = "#8B949E"
    else:
        card_bg = "#FFFDFB"
        border = "#EAE0D6"
        title_c = "#1F2328"
        desc_c = "#59636E"
        badge_bg_op = "0.11"
        tag_bg = "#F7F3EE"
        tag_stroke = "#E7DDD2"
        tag_text = "#57606A"
        arrow_c = "#8B949E"

    # Build bottom tags cleanly left-to-right
    tag_x = 22
    tag_markup: list[str] = []
    for t in proj["tags"]:
        tw = int(round(measure_pill_text(t, 10.5) + 16))
        tag_markup.append(
            f'<rect x="{tag_x}" y="103" width="{tw}" height="20" rx="10" fill="{tag_bg}" stroke="{tag_stroke}" stroke-width="1"/>'
            f'<text x="{tag_x + tw / 2:.1f}" y="116.5" text-anchor="middle" font-size="10.2" font-weight="500" fill="{tag_text}">{html.escape(t)}</text>'
        )
        tag_x += tw + 7

    badge_w = int(round(measure_pill_text(proj["badge"], 10.0) + 18))
    badge_x = 414 - badge_w
    icon_svg = proj["icon"].format(c=accent)
    title_fs = "14.2" if len(proj["title"]) > 24 else "15"

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 436 138" width="436" height="138" '
        f'font-family="{SANS}" role="img" aria-label="{html.escape(proj["title"])}">\n'
        f'  <title>{html.escape(proj["title"])}</title>\n'
        f'  <rect x="1" y="1" width="434" height="136" rx="14" fill="{card_bg}" stroke="{border}" stroke-width="1.2"/>\n'
        f'  <rect x="1" y="14" width="3.5" height="28" rx="1.8" fill="{accent}" fill-opacity="0.88"/>\n'
        f'  <rect x="22" y="18" width="28" height="28" rx="8" fill="{accent}" fill-opacity="{badge_bg_op}"/>\n'
        f'  <g transform="translate(27, 23)">{icon_svg}</g>\n'
        f'  <text x="58" y="36.5" font-size="{title_fs}" font-weight="700" fill="{title_c}">{html.escape(proj["title"])}</text>\n'
        f'  <rect x="{badge_x}" y="22" width="{badge_w}" height="20" rx="10" fill="{accent}" fill-opacity="{badge_bg_op}" stroke="{accent}" stroke-opacity="0.4" stroke-width="1"/>\n'
        f'  <text x="{badge_x + badge_w / 2:.1f}" y="35.3" text-anchor="middle" font-size="10" font-weight="600" fill="{accent}">{html.escape(proj["badge"])}</text>\n'
        f'  <text x="22" y="69" font-size="12.2" fill="{desc_c}">{html.escape(proj["desc1"])}</text>\n'
        f'  <text x="22" y="87" font-size="12.2" fill="{desc_c}">{html.escape(proj["desc2"])}</text>\n'
        f'  {"".join(tag_markup)}\n'
        f'  <text x="414" y="117" text-anchor="end" font-size="13" fill="{arrow_c}">&#8599;</text>\n'
        f'</svg>\n'
    )


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    CARDS_DIR.mkdir(parents=True, exist_ok=True)

    (ASSETS_DIR / "hero-day.svg").write_text(build_hero(dark=False), encoding="utf-8", newline="\n")
    (ASSETS_DIR / "hero-night.svg").write_text(build_hero(dark=True), encoding="utf-8", newline="\n")
    (ASSETS_DIR / "footer-day.svg").write_text(build_footer(dark=False), encoding="utf-8", newline="\n")
    (ASSETS_DIR / "footer-night.svg").write_text(build_footer(dark=True), encoding="utf-8", newline="\n")

    for proj in PROJECTS:
        (CARDS_DIR / f"{proj['slug']}-day.svg").write_text(
            build_card(proj, dark=False), encoding="utf-8", newline="\n"
        )
        (CARDS_DIR / f"{proj['slug']}-night.svg").write_text(
            build_card(proj, dark=True), encoding="utf-8", newline="\n"
        )

    print(f"Generated hero, footer, and {len(PROJECTS) * 2} card SVGs in {ASSETS_DIR}")


if __name__ == "__main__":
    main()
