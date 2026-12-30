"""Generate crisp outlined pill chips, category labels, and field-guide SVGs for wcx1208."""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHIPS_DIR = ROOT / "chips"

FONT_STACK = "Segoe UI, -apple-system, BlinkMacSystemFont, Helvetica Neue, Arial, sans-serif"

# Warm coral / terracotta / sage / mineral palette — legible on both #FFFFFF and #0D1117
CORAL = "#D95D39"
APRICOT = "#E07A52"
OCHRE = "#C48435"
SAGE = "#6B945E"
TEAL = "#5596A8"
INDIGO = "#8286D4"

# Original 16x16 minimalist vector icons (coordinates inside 0..16 box)
ICONS: dict[str, str] = {
    "mcp": (
        '<path d="M3 11.5 L7.5 7 A2.2 2.2 0 0 1 10.6 10.1 L6.1 14.6" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>'
        '<path d="M5.4 9.1 L9.9 4.6 A2.2 2.2 0 0 1 13 7.7 L8.5 12.2" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>'
        '<circle cx="12.5" cy="12.5" r="1.4" fill="{c}"/>'
    ),
    "agent-skills": (
        '<polygon points="8,1.8 13.4,4.9 13.4,11.1 8,14.2 2.6,11.1 2.6,4.9" fill="{c}" fill-opacity="0.18" stroke="{c}" stroke-width="1.4" stroke-linejoin="round"/>'
        '<circle cx="8" cy="8" r="2.1" fill="{c}"/>'
    ),
    "antigravity": (
        '<circle cx="8" cy="8.2" r="2.2" fill="{c}"/>'
        '<ellipse cx="8" cy="8.2" rx="6.2" ry="2.7" transform="rotate(-28 8 8.2)" fill="none" stroke="{c}" stroke-width="1.4"/>'
        '<circle cx="12.8" cy="4.4" r="1.3" fill="{c}"/>'
    ),
    "multi-agent": (
        '<line x1="8" y1="3.6" x2="3.6" y2="11.8" stroke="{c}" stroke-width="1.3" stroke-opacity="0.7"/>'
        '<line x1="8" y1="3.6" x2="12.4" y2="11.8" stroke="{c}" stroke-width="1.3" stroke-opacity="0.7"/>'
        '<line x1="3.6" y1="11.8" x2="12.4" y2="11.8" stroke="{c}" stroke-width="1.3" stroke-opacity="0.7"/>'
        '<circle cx="8" cy="3.6" r="2.1" fill="{c}"/>'
        '<circle cx="3.6" cy="11.8" r="2.1" fill="{c}"/>'
        '<circle cx="12.4" cy="11.8" r="2.1" fill="{c}"/>'
    ),
    "cli-tooling": (
        '<rect x="1.8" y="2.8" width="12.4" height="10.4" rx="2.4" fill="none" stroke="{c}" stroke-width="1.4"/>'
        '<polyline points="4.6,6.2 7.2,8.2 4.6,10.2" fill="none" stroke="{c}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
        '<line x1="8.6" y1="10.2" x2="11.6" y2="10.2" stroke="{c}" stroke-width="1.5" stroke-linecap="round"/>'
    ),
    "automation": (
        '<path d="M12.6 6.4 A4.9 4.9 0 0 0 4.1 5.2" fill="none" stroke="{c}" stroke-width="1.5" stroke-linecap="round"/>'
        '<polyline points="11.1,6.5 13.0,6.8 13.2,4.8" fill="none" stroke="{c}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M3.4 9.6 A4.9 4.9 0 0 0 11.9 10.8" fill="none" stroke="{c}" stroke-width="1.5" stroke-linecap="round"/>'
        '<polyline points="4.9,9.5 3.0,9.2 2.8,11.2" fill="none" stroke="{c}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "python": (
        '<path d="M8 2.2 C5.3 2.2 5.4 3.4 5.4 3.4 L5.4 5.6 L8.2 5.6 L8.2 6.3 L4.1 6.3 C4.1 6.3 2.2 6.1 2.2 8.8 C2.2 11.5 3.8 11.3 3.8 11.3 L4.9 11.3 L4.9 9.7 C4.9 9.7 4.8 8.0 6.5 8.0 L9.5 8.0 C9.5 8.0 10.9 8.0 10.9 6.6 L10.9 3.6 C10.9 3.6 11.1 2.2 8 2.2 Z" fill="{c}" fill-opacity="0.88"/>'
        '<path d="M8 13.8 C10.7 13.8 10.6 12.6 10.6 12.6 L10.6 10.4 L7.8 10.4 L7.8 9.7 L11.9 9.7 C11.9 9.7 13.8 9.9 13.8 7.2 C13.8 4.5 12.2 4.7 12.2 4.7 L11.1 4.7 L11.1 6.3 C11.1 6.3 11.2 8.0 9.5 8.0 L6.5 8.0 C6.5 8.0 5.1 8.0 5.1 9.4 L5.1 12.4 C5.1 12.4 4.9 13.8 8 13.8 Z" fill="{c}" fill-opacity="0.52"/>'
        '<circle cx="6.7" cy="4.0" r="0.7" fill="#ffffff"/>'
        '<circle cx="9.3" cy="12.0" r="0.7" fill="#ffffff"/>'
    ),
    "latex": (
        '<path d="M12.2 3.2 H4.4 L8.6 8 L4.4 12.8 H12.2" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "matplotlib": (
        '<line x1="2.6" y1="13.2" x2="13.6" y2="13.2" stroke="{c}" stroke-width="1.4" stroke-linecap="round"/>'
        '<line x1="2.6" y1="2.8" x2="2.6" y2="13.2" stroke="{c}" stroke-width="1.4" stroke-linecap="round"/>'
        '<path d="M4.2 10.6 Q6.4 4.6 8.4 7.8 T13.0 4.2" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>'
        '<circle cx="8.4" cy="7.8" r="1.2" fill="{c}"/>'
        '<circle cx="13.0" cy="4.2" r="1.2" fill="{c}"/>'
    ),
    "scientific-writing": (
        '<path d="M3.6 2.4 H9.8 L12.6 5.2 V13.6 H3.6 Z" fill="none" stroke="{c}" stroke-width="1.4" stroke-linejoin="round"/>'
        '<polyline points="9.6,2.4 9.6,5.4 12.6,5.4" fill="none" stroke="{c}" stroke-width="1.3" stroke-linejoin="round"/>'
        '<line x1="5.6" y1="8.0" x2="10.4" y2="8.0" stroke="{c}" stroke-width="1.3" stroke-linecap="round"/>'
        '<line x1="5.6" y1="10.6" x2="9.4" y2="10.6" stroke="{c}" stroke-width="1.3" stroke-linecap="round"/>'
    ),
    "result-audit": (
        '<path d="M8 2.0 L13.0 4.0 V7.8 C13.0 11.1 10.8 13.1 8 14.2 C5.2 13.1 3.0 11.1 3.0 7.8 V4.0 Z" fill="{c}" fill-opacity="0.14" stroke="{c}" stroke-width="1.4" stroke-linejoin="round"/>'
        '<polyline points="5.6,8.2 7.3,9.9 10.6,6.4" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "local-ocr": (
        '<path d="M2.6 5.6 V3.4 C2.6 2.9 3.0 2.6 3.5 2.6 H5.6 M10.4 2.6 H12.5 C13.0 2.6 13.4 2.9 13.4 3.4 V5.6 M13.4 10.4 V12.5 C13.4 13.0 13.0 13.4 12.5 13.4 H10.4 M5.6 13.4 H3.5 C3.0 13.4 2.6 13.0 2.6 12.5 V10.4" fill="none" stroke="{c}" stroke-width="1.4" stroke-linecap="round"/>'
        '<line x1="4.6" y1="8" x2="11.4" y2="8" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>'
    ),
    "kotlin-compose": (
        '<polygon points="2.8,2.8 13.2,2.8 8.0,8.0 13.2,13.2 2.8,13.2" fill="{c}" fill-opacity="0.22" stroke="{c}" stroke-width="1.4" stroke-linejoin="round"/>'
        '<line x1="2.8" y1="13.2" x2="8.0" y2="8.0" stroke="{c}" stroke-width="1.3"/>'
    ),
    "react": (
        '<circle cx="8" cy="8" r="1.6" fill="{c}"/>'
        '<ellipse cx="8" cy="8" rx="6.0" ry="2.4" fill="none" stroke="{c}" stroke-width="1.2"/>'
        '<ellipse cx="8" cy="8" rx="6.0" ry="2.4" transform="rotate(60 8 8)" fill="none" stroke="{c}" stroke-width="1.2"/>'
        '<ellipse cx="8" cy="8" rx="6.0" ry="2.4" transform="rotate(120 8 8)" fill="none" stroke="{c}" stroke-width="1.2"/>'
    ),
    "typescript": (
        '<rect x="2.2" y="2.2" width="11.6" height="11.6" rx="2.2" fill="{c}" fill-opacity="0.16" stroke="{c}" stroke-width="1.4"/>'
        '<text x="8" y="11.2" text-anchor="middle" font-size="7.6" font-weight="700" fill="{c}">TS</text>'
    ),
    "capacitor": (
        '<polyline points="2.4,5.4 6.2,9.2 10.0,5.4" fill="none" stroke="{c}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
        '<polyline points="6.0,10.6 9.8,6.8 13.6,10.6" fill="none" stroke="{c}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "pwa": (
        '<rect x="4.2" y="1.8" width="7.6" height="12.4" rx="1.8" fill="none" stroke="{c}" stroke-width="1.4"/>'
        '<line x1="6.8" y1="12.0" x2="9.2" y2="12.0" stroke="{c}" stroke-width="1.4" stroke-linecap="round"/>'
        '<path d="M6.3 6.6 L7.8 5.2 L9.7 6.6" fill="none" stroke="{c}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "nodejs": (
        '<polygon points="8,1.8 13.3,4.9 13.3,11.1 8,14.2 2.7,11.1 2.7,4.9" fill="none" stroke="{c}" stroke-width="1.45" stroke-linejoin="round"/>'
        '<path d="M6.0 10.4 V5.6 L10.0 10.4 V5.6" fill="none" stroke="{c}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "threejs": (
        '<polygon points="8,2.2 13.4,12.6 2.6,12.6" fill="none" stroke="{c}" stroke-width="1.4" stroke-linejoin="round"/>'
        '<polygon points="8,6.2 10.6,11.2 5.4,11.2" fill="{c}" fill-opacity="0.22" stroke="{c}" stroke-width="1.1" stroke-linejoin="round"/>'
    ),
    "blender-cycles": (
        '<circle cx="9.2" cy="8.8" r="4.0" fill="none" stroke="{c}" stroke-width="1.45"/>'
        '<circle cx="9.2" cy="8.8" r="1.6" fill="{c}"/>'
        '<line x1="2.4" y1="6.2" x2="6.2" y2="6.2" stroke="{c}" stroke-width="1.45" stroke-linecap="round"/>'
        '<line x1="4.0" y1="3.4" x2="7.5" y2="5.6" stroke="{c}" stroke-width="1.45" stroke-linecap="round"/>'
        '<line x1="3.4" y1="11.2" x2="6.0" y2="9.4" stroke="{c}" stroke-width="1.45" stroke-linecap="round"/>'
    ),
    "p5js": (
        '<line x1="8" y1="2.4" x2="8" y2="13.6" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>'
        '<line x1="3.0" y1="5.4" x2="13.0" y2="10.6" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>'
        '<line x1="13.0" y1="5.4" x2="3.0" y2="10.6" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>'
        '<circle cx="8" cy="8" r="1.4" fill="{c}"/>'
    ),
    "web-audio": (
        '<path d="M2.2 8.0 Q3.8 3.6 5.4 8.0 T8.6 8.0 T11.8 8.0 T14.0 8.0" fill="none" stroke="{c}" stroke-width="1.55" stroke-linecap="round"/>'
    ),
    "stm32": (
        '<rect x="4.4" y="4.4" width="7.2" height="7.2" rx="1.2" fill="{c}" fill-opacity="0.16" stroke="{c}" stroke-width="1.4"/>'
        '<path d="M6.4 2.0 V4.2 M9.6 2.0 V4.2 M6.4 11.8 V14.0 M9.6 11.8 V14.0 M2.0 6.4 H4.2 M2.0 9.6 H4.2 M11.8 6.4 H14.0 M11.8 9.6 H14.0" stroke="{c}" stroke-width="1.3" stroke-linecap="round"/>'
    ),
    "raspberry-pi": (
        '<circle cx="8" cy="9.2" r="4.0" fill="{c}" fill-opacity="0.16" stroke="{c}" stroke-width="1.4"/>'
        '<path d="M8 5.2 C7.2 3.2 5.4 2.8 5.2 4.2 C6.4 4.8 7.2 5.0 8 5.2 Z" fill="{c}"/>'
        '<path d="M8 5.2 C8.8 3.2 10.6 2.8 10.8 4.2 C9.6 4.8 8.8 5.0 8 5.2 Z" fill="{c}"/>'
        '<circle cx="6.8" cy="8.8" r="0.8" fill="{c}"/>'
        '<circle cx="9.2" cy="8.8" r="0.8" fill="{c}"/>'
        '<circle cx="8.0" cy="10.8" r="0.8" fill="{c}"/>'
    ),
}

GROUPS = [
    {
        "id": "label-0",
        "guide_id": "guide-0",
        "title": "AGENTS",
        "color": SAGE,
        "rosette_accent": "#527B48",
        "items": [
            ("mcp", "MCP", CORAL, "Model Context Protocol servers and tool interfaces that let AI agents inspect files, run checks, and collaborate deterministically."),
            ("agent-skills", "Agent Skills", APRICOT, "Modular reusable SOPs, verification rules, and workflow playbooks packaged for multi-model coding assistants."),
            ("antigravity", "Antigravity", INDIGO, "Desktop patch helpers, pluggable renderer adapters, and resilient monitoring built for Antigravity Desktop on Windows."),
            ("multi-agent", "Multi-Agent", SAGE, "Structured coordinator-worker-verifier swarms that split architecture, implementation, documentation, and security gates."),
            ("cli-tooling", "CLI Tooling", TEAL, "Cross-platform command-line utilities with explicit exit codes, JSON diagnostics, transactional backups, and offline tests."),
            ("automation", "Automation", OCHRE, "Repeatable release pipelines, asset generators, and headless visual verification scripts with zero manual toil."),
        ],
    },
    {
        "id": "label-1",
        "guide_id": "guide-1",
        "title": "RESEARCH",
        "color": CORAL,
        "rosette_accent": "#BA4A29",
        "items": [
            ("python", "Python", TEAL, "Primary language for research pipelines, data verification, Blender automation, and portable CLI kits."),
            ("latex", "LaTeX", INDIGO, "Structured mathematical notation, equation layout, and clean manuscript compilation alongside Word/PDF exports."),
            ("matplotlib", "Matplotlib", CORAL, "Publication-grade scientific figures with disciplined typography, colorblind-safe palettes, and vector export."),
            ("scientific-writing", "Scientific Writing", SAGE, "Evidence-backed drafting workflows, anti-AI prose linting, metadata scrubbing, and structured manuscript reviews."),
            ("result-audit", "Result Audit", OCHRE, "Cross-file quantitative reconciliation binding every table value and manuscript number to verified calculation outputs."),
            ("local-ocr", "Local OCR", APRICOT, "Offline bilingual literature indexing, full-text search, and OCR pipelines over local PDF libraries without cloud lock-in."),
        ],
    },
    {
        "id": "label-2",
        "guide_id": "guide-2",
        "title": "APPS",
        "color": TEAL,
        "rosette_accent": "#386D7D",
        "items": [
            ("kotlin-compose", "Kotlin Compose", INDIGO, "Native Android packaging and UI shells paired with offline data bundles and embedded pronunciation audio."),
            ("react", "React", TEAL, "Component-driven interfaces with calm tactile motion, dual-theme glassmorphism, and local state resilience."),
            ("typescript", "TypeScript", INDIGO, "Typed frontend logic for habit tracking, snapshot recovery, and deterministic browser simulations."),
            ("capacitor", "Capacitor", CORAL, "Bridging modern offline-first web apps into signed Android APKs while sharing one clean codebase."),
            ("pwa", "PWA", SAGE, "Single-file and Progressive Web Apps that open instantly, work offline, and keep 100% of user data on device."),
            ("nodejs", "Node.js", OCHRE, "Zero-bloat runtime companions, build utilities, and automated test scripts with Node's native test runner."),
        ],
    },
    {
        "id": "label-3",
        "guide_id": "guide-3",
        "title": "VISUAL & HW",
        "color": OCHRE,
        "rosette_accent": "#A66B22",
        "items": [
            ("threejs", "Three.js", INDIGO, "Deterministic WebGL physics scenes and frame-locked camera synchronization for scientific documentary visuals."),
            ("blender-cycles", "Blender Cycles", CORAL, "Scriptable GPU ray-traced 3D environments rendered cleanly from Python scene generators."),
            ("p5js", "p5.js", APRICOT, "Procedural illustration, parametric inverse-kinematics rigs, and 20-era artistic animation driven by pure functions."),
            ("web-audio", "Web Audio", TEAL, "Synthesized multi-instrument soundtracks and offline high-fidelity audio rendering written directly in code."),
            ("stm32", "STM32", SAGE, "Embedded firmware, deterministic serial communication, and closed-loop actuator control."),
            ("raspberry-pi", "Raspberry Pi", OCHRE, "Edge computer vision pipelines and real-time host coordination for hardware prototypes."),
        ],
    },
]


def measure_text(text: str, font_size: float = 12.0, tracking: float = 0.0) -> float:
    """Conservative proportional width estimator for Segoe UI / Helvetica sans-serif."""
    wide = set("WMQGO@#%")
    medium_wide = set("ABCDEFHKNPRUVXYZmw&")
    narrow = set("ijlI1.,;:'|!()[]/ ")
    total = 0.0
    for ch in text:
        if ch in wide:
            total += 0.78
        elif ch in medium_wide:
            total += 0.64
        elif ch in narrow:
            total += 0.31
        elif ch.isupper():
            total += 0.62
        else:
            total += 0.53
    return total * font_size + max(0, len(text) - 1) * tracking


def rosette_svg(cx: float, cy: float, color: str, accent: str, dur: str = "22s") -> str:
    """Original 4-petal botanical compass rosette mark."""
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f})">'
        f'<g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="{dur}" repeatCount="indefinite"/>'
        f'<ellipse cx="0" cy="-5.4" rx="2.3" ry="3.4" fill="{color}" fill-opacity="0.88"/>'
        f'<ellipse cx="5.4" cy="0" rx="3.4" ry="2.3" fill="{color}" fill-opacity="0.88"/>'
        f'<ellipse cx="0" cy="5.4" rx="2.3" ry="3.4" fill="{color}" fill-opacity="0.88"/>'
        f'<ellipse cx="-5.4" cy="0" rx="3.4" ry="2.3" fill="{color}" fill-opacity="0.88"/>'
        f'<circle cx="3.8" cy="-3.8" r="1.2" fill="{accent}" fill-opacity="0.7"/>'
        f'<circle cx="3.8" cy="3.8" r="1.2" fill="{accent}" fill-opacity="0.7"/>'
        f'<circle cx="-3.8" cy="3.8" r="1.2" fill="{accent}" fill-opacity="0.7"/>'
        f'<circle cx="-3.8" cy="-3.8" r="1.2" fill="{accent}" fill-opacity="0.7"/>'
        f'</g>'
        f'<circle r="2.2" fill="{accent}"/>'
        f'</g>'
    )


def build_label_svg(title: str, color: str, accent: str) -> str:
    text_w = measure_text(title, font_size=10.5, tracking=1.6)
    width = int(round(30 + text_w + 10))
    safe_title = html.escape(title)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 32" width="{width}" height="32" '
        f'font-family="{FONT_STACK}">'
        f'<title>{safe_title}</title>'
        f'{rosette_svg(14, 16, color, accent, dur="24s")}'
        f'<text x="30" y="20" font-size="10.5" font-weight="600" letter-spacing="1.6" fill="#7D8590">{safe_title}</text>'
        f'</svg>\n'
    )


def build_chip_svg(slug: str, label: str, color: str) -> str:
    text_w = measure_text(label, font_size=12.0, tracking=0.15)
    # 12px left pad + 15px icon + 7px gap + text + 13px right pad
    pill_w = int(round(12 + 15 + 7 + text_w + 13))
    svg_w = pill_w + 2
    safe_label = html.escape(label)
    icon_markup = ICONS[slug].format(c=color)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {svg_w} 32" width="{svg_w}" height="32" '
        f'font-family="{FONT_STACK}">'
        f'<title>{safe_label}</title>'
        f'<rect x="1" y="4" width="{pill_w}" height="24" rx="12" '
        f'fill="{color}" fill-opacity="0.08" stroke="{color}" stroke-opacity="0.88" stroke-width="1.3"/>'
        f'<g transform="translate(11.5, 8.2) scale(0.95)">{icon_markup}</g>'
        f'<text x="33.5" y="20.2" font-size="12" font-weight="600" letter-spacing="0.15" fill="{color}">{safe_label}</text>'
        f'</svg>\n'
    )


def wrap_line(text: str, max_chars: int = 86) -> list[str]:
    words = text.split(" ")
    lines: list[str] = []
    cur = ""
    for w in words:
        candidate = f"{cur} {w}".strip()
        if len(candidate) <= max_chars:
            cur = candidate
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def build_guide_svg(group: dict) -> str:
    title = group["title"]
    color = group["color"]
    accent = group["rosette_accent"]
    items = group["items"]

    width = 860
    row_y = 62
    row_blocks: list[str] = []

    for idx, (slug, label, item_color, desc) in enumerate(items):
        wrapped = wrap_line(desc, max_chars=102)
        icon_markup = ICONS[slug].format(c=item_color)
        safe_label = html.escape(label)
        block = [
            f'<g>',
            f'  <rect x="28" y="{row_y}" width="32" height="32" rx="9" fill="{item_color}" fill-opacity="0.12" stroke="{item_color}" stroke-opacity="0.35" stroke-width="1"/>',
            f'  <g transform="translate(36, {row_y + 8}) scale(1.0)">{icon_markup}</g>',
            f'  <text x="74" y="{row_y + 12}" font-size="13.5" font-weight="700" fill="{item_color}">{safe_label}</text>',
        ]
        line_y = row_y + 29
        for line in wrapped:
            block.append(
                f'  <text x="74" y="{line_y}" font-size="12.5" fill="#7D8590">{html.escape(line)}</text>'
            )
            line_y += 17
        row_h = max(46, (line_y - row_y) + 6)
        if idx < len(items) - 1:
            sep_y = row_y + row_h - 4
            block.append(
                f'  <line x1="74" y1="{sep_y}" x2="824" y2="{sep_y}" stroke="{color}" stroke-opacity="0.16" stroke-width="1"/>'
            )
        block.append("</g>")
        row_blocks.append("\n".join(block))
        row_y += row_h + 6

    height = row_y + 12
    safe_title = html.escape(title)
    body = "\n".join(row_blocks)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
        f'font-family="{FONT_STACK}">'
        f'<title>{safe_title} field guide</title>\n'
        f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="14" '
        f'fill="{color}" fill-opacity="0.045" stroke="{color}" stroke-opacity="0.36" stroke-width="1.2"/>\n'
        f'{rosette_svg(28, 28, color, accent, dur="28s")}\n'
        f'<text x="46" y="32" font-size="11" font-weight="700" letter-spacing="2" fill="#7D8590">{safe_title}</text>\n'
        f'{body}\n'
        f'</svg>\n'
    )


def main() -> None:
    CHIPS_DIR.mkdir(parents=True, exist_ok=True)
    count = 0
    for group in GROUPS:
        label_path = CHIPS_DIR / f"{group['id']}.svg"
        label_path.write_text(
            build_label_svg(group["title"], group["color"], group["rosette_accent"]),
            encoding="utf-8",
            newline="\n",
        )
        count += 1

        for slug, label, color, _desc in group["items"]:
            chip_path = CHIPS_DIR / f"{slug}.svg"
            chip_path.write_text(
                build_chip_svg(slug, label, color),
                encoding="utf-8",
                newline="\n",
            )
            count += 1

        guide_path = CHIPS_DIR / f"{group['guide_id']}.svg"
        guide_path.write_text(
            build_guide_svg(group),
            encoding="utf-8",
            newline="\n",
        )
        count += 1

    print(f"Generated {count} SVG files in {CHIPS_DIR}")


if __name__ == "__main__":
    main()
