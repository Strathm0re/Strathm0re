#!/usr/bin/env python3
"""Generate cohesive light/dark SVG assets for Strathm0re's GitHub profile README.

Produces:
  - assets/hero-light.svg, assets/hero-dark.svg
  - assets/closed-loop-light.svg, assets/closed-loop-dark.svg
  - assets/tech-stack-light.svg, assets/tech-stack-dark.svg
"""

from __future__ import annotations

import math
import os
from pathlib import Path

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"

THEMES = {
    "light": {
        "bg": "#FFFFFF",
        "surface": "#F8FAFC",
        "surface_alt": "#F1F5F9",
        "border": "#E2E8F0",
        "border_strong": "#CBD5E1",
        "ink": "#0F172A",
        "ink_2": "#475569",
        "muted": "#64748B",
        "grid_dot": "#CBD5E1",
        "grid_opacity": "0.55",
        "lattice": "#94A3B8",
        "lattice_accent": "#0284C7",
        "lattice_violet": "#6366F1",
        "pill_bg": "#F1F5F9",
        "pill_border": "#E2E8F0",
        "pill_text": "#334155",
        "badge_bg": "#EEF2FF",
        "badge_border": "#C7D2FE",
        "badge_text": "#4338CA",
        "glow_a": "#38BDF8",
        "glow_b": "#818CF8",
        "glow_opacity": "0.14",
        "edge": "#64748B",
        "edge_label_bg": "#FFFFFF",
        "edge_label_border": "#E2E8F0",
        "feedback": "#059669",
        "feedback_bg": "#ECFDF5",
        "feedback_border": "#A7F3D0",
        "roles": {
            "model": {"stroke": "#6366F1", "bg": "#EEF2FF", "border": "#C7D2FE", "card_tint": "#FAF9FF"},
            "flow":  {"stroke": "#0284C7", "bg": "#E0F2FE", "border": "#BAE6FD", "card_tint": "#F5FAFF"},
            "grow":  {"stroke": "#059669", "bg": "#D1FAE5", "border": "#A7F3D0", "card_tint": "#F4FBF8"},
            "data":  {"stroke": "#D97706", "bg": "#FEF3C7", "border": "#FDE68A", "card_tint": "#FFFBF2"},
        },
        "shadow_color": "#0F172A",
        "shadow_opacity": "0.04",
        "chip_groups": {
            "ml":   {"dot": "#6366F1", "bg": "#EEF2FF", "border": "#C7D2FE", "text": "#3730A3"},
            "auto": {"dot": "#0284C7", "bg": "#E0F2FE", "border": "#BAE6FD", "text": "#075985"},
            "ai":   {"dot": "#059669", "bg": "#ECFDF5", "border": "#A7F3D0", "text": "#065F46"},
        },
    },
    "dark": {
        "bg": "#0D1117",
        "surface": "#161B22",
        "surface_alt": "#1C2128",
        "border": "#30363D",
        "border_strong": "#3D444D",
        "ink": "#F0F6FC",
        "ink_2": "#9EAAB8",
        "muted": "#7D8590",
        "grid_dot": "#30363D",
        "grid_opacity": "0.75",
        "lattice": "#3D444D",
        "lattice_accent": "#38BDF8",
        "lattice_violet": "#818CF8",
        "pill_bg": "#21262D",
        "pill_border": "#30363D",
        "pill_text": "#C9D1D9",
        "badge_bg": "#1E1B4B",
        "badge_border": "#3730A3",
        "badge_text": "#A5B4FC",
        "glow_a": "#0EA5E9",
        "glow_b": "#6366F1",
        "glow_opacity": "0.18",
        "edge": "#8B949E",
        "edge_label_bg": "#0D1117",
        "edge_label_border": "#30363D",
        "feedback": "#34D399",
        "feedback_bg": "#0D241C",
        "feedback_border": "#1F5A45",
        "roles": {
            "model": {"stroke": "#A5B4FC", "bg": "#1E1B4B", "border": "#3730A3", "card_tint": "#171826"},
            "flow":  {"stroke": "#38BDF8", "bg": "#0C293B", "border": "#1D4E6E", "card_tint": "#121C25"},
            "grow":  {"stroke": "#34D399", "bg": "#0D281F", "border": "#1D5A45", "card_tint": "#121F1A"},
            "data":  {"stroke": "#FBBF24", "bg": "#2A200D", "border": "#604816", "card_tint": "#1E1A13"},
        },
        "shadow_color": "#000000",
        "shadow_opacity": "0.35",
        "chip_groups": {
            "ml":   {"dot": "#818CF8", "bg": "#1B1E36", "border": "#313669", "text": "#C7D2FE"},
            "auto": {"dot": "#38BDF8", "bg": "#0F2433", "border": "#1D4B6A", "text": "#BAE6FD"},
            "ai":   {"dot": "#34D399", "bg": "#0E261E", "border": "#1C5440", "text": "#A7F3D0"},
        },
    },
}


# ---------------------------------------------------------------------------
# 1. Hero Banner SVG (1200 x 268)
# ---------------------------------------------------------------------------
def _hex_ring(cx: float, cy: float, r: float) -> list[tuple[float, float]]:
    return [
        (cx + r * math.cos(math.radians(60 * i - 30)), cy + r * math.sin(math.radians(60 * i - 30)))
        for i in range(6)
    ]


def _poly_str(pts: list[tuple[float, float]]) -> str:
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def build_hero(t: dict) -> str:
    W, H = 1200, 276

    # Subtle molecular crystal lattice on the right side
    r = 26.0
    dx = math.sqrt(3) * r
    dy = 1.5 * r
    rings = []
    centers = [
        (955, 86),
        (955 + dx, 86),
        (955 + 2 * dx, 86),
        (955 - dx * 0.5, 86 + dy),
        (955 + dx * 0.5, 86 + dy),
        (955 + dx * 1.5, 86 + dy),
        (955 + dx * 2.5, 86 + dy),
        (955, 86 + 2 * dy),
        (955 + dx, 86 + 2 * dy),
        (955 + 2 * dx, 86 + 2 * dy),
        (955 + dx * 3.0, 86 + 2 * dy),
        (955 + dx * 3.5, 86 + dy),
        (955 + dx * 3.0, 86),
    ]
    lattice_elems = []
    highlight_idxs = {4, 5, 8}
    for i, (cx, cy) in enumerate(centers):
        pts = _hex_ring(cx, cy, r)
        stroke = t["lattice_accent"] if i in (4, 8) else (t["lattice_violet"] if i == 5 else t["lattice"])
        sw = "1.45" if i in highlight_idxs else "1.0"
        op = "0.72" if i in highlight_idxs else "0.28"
        fill = t["lattice_accent"] if i == 4 else (t["lattice_violet"] if i == 5 else "none")
        fop = "0.08" if i in (4, 5) else "0"
        lattice_elems.append(
            f'<polygon points="{_poly_str(pts)}" fill="{fill}" fill-opacity="{fop}" '
            f'stroke="{stroke}" stroke-width="{sw}" stroke-opacity="{op}"/>'
        )
        # Double-bond inner ticks on the two highlighted cocrystal rings
        if i in (4, 5):
            inner_pts = _hex_ring(cx, cy, r * 0.72)
            for a, b in [(0, 1), (2, 3), (4, 5)]:
                x1, y1 = inner_pts[a]
                x2, y2 = inner_pts[b]
                lattice_elems.append(
                    f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                    f'stroke="{stroke}" stroke-width="1.2" stroke-opacity="0.55"/>'
                )

    # Hydrogen-bond dotted bridge between the two highlighted rings (cocrystal motif!)
    c4 = centers[4]
    c5 = centers[5]
    p4_right = _hex_ring(c4[0], c4[1], r)[0]
    p5_left = _hex_ring(c5[0], c5[1], r)[3]
    lattice_elems.append(
        f'<line x1="{p4_right[0]:.1f}" y1="{p4_right[1]:.1f}" x2="{p5_left[0]:.1f}" y2="{p5_left[1]:.1f}" '
        f'stroke="{t["feedback"]}" stroke-width="2.0" stroke-dasharray="3 3" stroke-opacity="0.85"/>'
    )

    # Key node dots on highlighted rings
    node_coords = [
        (c4[0] + r * math.cos(math.radians(a)), c4[1] + r * math.sin(math.radians(a)), t["lattice_accent"])
        for a in (-30, 90, 210)
    ] + [
        (c5[0] + r * math.cos(math.radians(a)), c5[1] + r * math.sin(math.radians(a)), t["lattice_violet"])
        for a in (30, 150, 270)
    ] + [
        (centers[8][0], centers[8][1] - r, t["feedback"]),
        (centers[8][0] + r * math.cos(math.radians(30)), centers[8][1] + r * math.sin(math.radians(30)), t["lattice_accent"]),
    ]
    for nx, ny, ncol in node_coords:
        lattice_elems.append(
            f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="3.4" fill="{t["bg"]}" stroke="{ncol}" stroke-width="1.75"/>'
        )

    # Subtle outer closed-loop orbit arc framing the lattice
    lattice_elems.append(
        f'<circle cx="1012" cy="134" r="108" fill="none" stroke="{t["lattice_accent"]}" '
        f'stroke-width="1" stroke-dasharray="4 6" stroke-opacity="0.28"/>'
    )

    # Bottom tags
    tags = [
        ("AI for Chemistry", False),
        ("Lab Automation", False),
        ("Causal × QC", False),
        ("JACS ’25", True),
    ]
    tx = 48
    tag_elems = []
    for label, featured in tags:
        tw = max(78, int(len(label) * 7.2 + 26))
        if featured:
            bg, bd, fg = t["badge_bg"], t["badge_border"], t["badge_text"]
        else:
            bg, bd, fg = t["pill_bg"], t["pill_border"], t["pill_text"]
        tag_elems.append(
            f'<rect x="{tx}" y="208" width="{tw}" height="28" rx="14" fill="{bg}" stroke="{bd}" stroke-width="1"/>'
            f'<text x="{tx + tw / 2:.1f}" y="226" text-anchor="middle" font-family="{MONO}" '
            f'font-size="11" font-weight="600" fill="{fg}">{label}</text>'
        )
        tx += tw + 10

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Strathmore — PhD Researcher at ShanghaiTech University">
  <defs>
    <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.9" fill="{t['grid_dot']}" opacity="{t['grid_opacity']}"/>
    </pattern>
    <radialGradient id="glowA" cx="84%" cy="32%" r="38%">
      <stop offset="0%" stop-color="{t['glow_a']}" stop-opacity="{t['glow_opacity']}"/>
      <stop offset="100%" stop-color="{t['glow_a']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowB" cx="72%" cy="80%" r="36%">
      <stop offset="0%" stop-color="{t['glow_b']}" stop-opacity="{t['glow_opacity']}"/>
      <stop offset="100%" stop-color="{t['glow_b']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="fadeLeft" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['surface']}" stop-opacity="1"/>
      <stop offset="56%" stop-color="{t['surface']}" stop-opacity="0.92"/>
      <stop offset="76%" stop-color="{t['surface']}" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="{t['surface']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="accentBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['lattice_violet']}"/>
      <stop offset="52%" stop-color="{t['lattice_accent']}"/>
      <stop offset="100%" stop-color="{t['feedback']}"/>
    </linearGradient>
    <clipPath id="cardClip">
      <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16"/>
    </clipPath>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect width="{W}" height="{H}" fill="{t['surface']}"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
    <rect width="{W}" height="{H}" fill="url(#glowA)"/>
    <rect width="{W}" height="{H}" fill="url(#glowB)"/>

    <!-- Molecular crystal lattice motif -->
    <g>{''.join(lattice_elems)}</g>

    <!-- Soft left readability scrim -->
    <rect width="{W}" height="{H}" fill="url(#fadeLeft)"/>

    <!-- Top hairline accent bar -->
    <rect x="0" y="0" width="{W}" height="3" fill="url(#accentBar)" opacity="0.9"/>

    <!-- Eyebrow -->
    <circle cx="53" cy="54" r="3.5" fill="{t['feedback']}"/>
    <text x="65" y="58" font-family="{MONO}" font-size="11.5" font-weight="600" letter-spacing="1.4" fill="{t['muted']}">SHANGHAITECH UNIVERSITY  ·  PHD RESEARCHER</text>

    <!-- Display Name -->
    <text x="48" y="122" font-family="{SANS}" font-size="54" font-weight="700" letter-spacing="-1.6" fill="{t['ink']}">Strathmore</text>

    <!-- Subtitle -->
    <text x="48" y="158" font-family="{SANS}" font-size="16.5" font-weight="400" fill="{t['ink_2']}">Building closed-loop chemistry systems where <tspan font-weight="600" fill="{t['ink']}">robotic wet-lab automation</tspan>, <tspan font-weight="600" fill="{t['ink']}">in-situ microscopy</tspan>,</text>
    <text x="48" y="180" font-family="{SANS}" font-size="16.5" font-weight="400" fill="{t['ink_2']}">and <tspan font-weight="600" fill="{t['ink']}">ML / quantum-chemistry models</tspan> inform each other.</text>

    <!-- Pill tags -->
    {''.join(tag_elems)}
  </g>

  <!-- Crisp outer border -->
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{t['border']}" stroke-width="1"/>
</svg>
'''


# ---------------------------------------------------------------------------
# 2. Closed-Loop Autonomous Experimentation SVG (1200 x 404)
# ---------------------------------------------------------------------------
ICONS = {
    "models": '''
      <circle cx="-8.5" cy="-8" r="2.6"/><circle cx="-8.5" cy="0" r="2.6"/><circle cx="-8.5" cy="8" r="2.6"/>
      <circle cx="8.5" cy="-4.5" r="2.6"/><circle cx="8.5" cy="4.5" r="2.6"/>
      <path d="M-5.9,-7.2 L5.9,-5.1 M-5.9,0 L5.9,-3.7 M-5.9,0 L5.9,3.7 M-5.9,7.2 L5.9,5.1"/>
    ''',
    "arm": '''
      <path d="M-10,10 H10"/>
      <rect x="-6.5" y="6.5" width="13" height="3.5" rx="1"/>
      <circle cx="0" cy="4.5" r="2"/>
      <path d="M-1.2,2.8 L-6,-5.5 L5.5,-9.5"/>
      <circle cx="-6" cy="-5.5" r="1.7" fill="currentColor" stroke="none"/>
      <circle cx="5.5" cy="-9.5" r="1.7" fill="currentColor" stroke="none"/>
      <path d="M7.2,-9.5 L11,-11.5 M7.2,-9.5 L11,-6.8"/>
    ''',
    "ot2": '''
      <rect x="-11" y="6" width="22" height="4.5" rx="1.2"/>
      <path d="M-8,6 V-8.5 H8 V6"/>
      <path d="M-8,-4 H8"/>
      <rect x="-2.2" y="-4" width="4.4" height="5.5" rx="0.8"/>
      <path d="M0,1.5 V4.2"/>
    ''',
    "scope": '''
      <path d="M-8.5,10.5 H8.5"/>
      <path d="M-3,10.5 V7.5"/>
      <path d="M-6,4.5 H5"/>
      <path d="M3.5,10.5 C7.5,7 7.5,0 3.5,-3"/>
      <path d="M-2.5,1.5 L3.5,-7.5"/>
      <path d="M1.2,-9.2 L5.8,-6"/>
      <path d="M-4.2,0.5 L-0.8,2.8"/>
    ''',
    "data": '''
      <ellipse cx="0" cy="-7" rx="9" ry="3.2"/>
      <path d="M-9,-7 V7 c0,1.8 4,3.2 9,3.2 s9,-1.4 9,-3.2 V-7"/>
      <path d="M-9,-2 c0,1.8 4,3.2 9,3.2 s9,-1.4 9,-3.2"/>
      <path d="M-9,2.8 c0,1.8 4,3.2 9,3.2 s9,-1.4 9,-3.2"/>
    ''',
}


def _edge_pill(cx: float, cy: float, label: str, bg: str, bd: str, fg: str, w: int | None = None) -> str:
    pw = w if w is not None else int(len(label) * 6.4 + 22)
    ph = 24
    return (
        f'<rect x="{cx - pw / 2:.1f}" y="{cy - ph / 2:.1f}" width="{pw}" height="{ph}" rx="12" '
        f'fill="{bg}" stroke="{bd}" stroke-width="1"/>'
        f'<text x="{cx:.1f}" y="{cy + 4:.1f}" text-anchor="middle" font-family="{MONO}" '
        f'font-size="10.5" font-weight="600" fill="{fg}">{label}</text>'
    )


def build_closed_loop(t: dict) -> str:
    W, H = 1200, 412
    CW, CH = 248, 114

    cards = [
        # (x, y, step, role, icon, title, subtitle, chip)
        (44,  76,  "01", "model", "models", "ML / QC Models",      "propose next experiments",  "BO · SHAP · PySCF"),
        (476, 76,  "02", "flow",  "arm",    "6-DoF Robot Arm",     "plate &amp; module handling", "automated transfer"),
        (908, 76,  "03", "flow",  "ot2",    "OT-2 Liquid Handler", "automated synthesis",       "protocol execution"),
        (908, 264, "04", "grow",  "scope",  "Optical Microscope",  "real-time in-situ imaging", "CV monitoring"),
        (476, 264, "05", "data",  "data",   "Experiment Data",     "images + measurements",     "structured archive"),
    ]

    card_svgs = []
    for x, y, step, role, icon, title, sub, chip in cards:
        r = t["roles"][role]
        # Card surface with subtle tint
        ix, iy = x + 36, y + 36
        icon_markup = ICONS[icon].replace("currentColor", r["stroke"])
        chip_w = int(len(chip.replace("·", ".")) * 6.0 + 18)
        card_svgs.append(f'''
  <g>
    <rect x="{x}" y="{y + 2}" width="{CW}" height="{CH}" rx="14" fill="{t['shadow_color']}" opacity="{t['shadow_opacity']}"/>
    <rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="14" fill="{r['card_tint']}" stroke="{t['border']}" stroke-width="1"/>
    <rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="14" fill="none" stroke="{r['border']}" stroke-width="1" opacity="0.65"/>
    <!-- Icon badge -->
    <rect x="{x + 16}" y="{y + 16}" width="40" height="40" rx="10" fill="{r['bg']}" stroke="{r['border']}" stroke-width="1"/>
    <g transform="translate({ix},{iy})" stroke="{r['stroke']}" stroke-width="1.65" fill="none" stroke-linecap="round" stroke-linejoin="round">{icon_markup}</g>
    <!-- Step index -->
    <text x="{x + CW - 16}" y="{y + 30}" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="600" fill="{r['stroke']}">{step}</text>
    <!-- Title + Subtitle -->
    <text x="{x + 16}" y="{y + 78}" font-family="{SANS}" font-size="15" font-weight="700" letter-spacing="-0.2" fill="{t['ink']}">{title}</text>
    <text x="{x + 16}" y="{y + 97}" font-family="{SANS}" font-size="12" fill="{t['ink_2']}">{sub}</text>
    <!-- Mini mono chip top-right bottom area? No, keep right side clean: put tiny pill aligned right of step -->
    <rect x="{x + CW - 16 - chip_w}" y="{y + 39}" width="{chip_w}" height="18" rx="9" fill="{r['bg']}" opacity="0.72"/>
    <text x="{x + CW - 16 - chip_w / 2:.1f}" y="{y + 51.5}" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="600" fill="{r['stroke']}">{chip}</text>
  </g>''')

    # Arrows: crisp orthogonal paths with rounded corner for feedback loop
    edge = t["edge"]
    fb = t["feedback"]

    # 01 -> 02 (x: 292 -> 476, y: 133)
    a1 = f'<path d="M 292,133 L 468,133" fill="none" stroke="{edge}" stroke-width="1.8" marker-end="url(#ah-edge)"/>'
    # 02 -> 03 (x: 724 -> 908, y: 133)
    a2 = f'<path d="M 724,133 L 900,133" fill="none" stroke="{edge}" stroke-width="1.8" marker-end="url(#ah-edge)"/>'
    # 03 -> 04 (x: 1032, y: 190 -> 264)
    a3 = f'<path d="M 1032,190 L 1032,256" fill="none" stroke="{edge}" stroke-width="1.8" marker-end="url(#ah-edge)"/>'
    # 04 -> 05 (x: 908 -> 724, y: 321)
    a4 = f'<path d="M 908,321 L 732,321" fill="none" stroke="{edge}" stroke-width="1.8" marker-end="url(#ah-edge)"/>'
    # 05 -> 01 rounded orthogonal feedback path: (476, 321) -> left -> curve up -> (168, 198)
    a5 = (
        f'<path d="M 476,321 L 192,321 Q 168,321 168,297 L 168,198" '
        f'fill="none" stroke="{fb}" stroke-width="2.1" stroke-dasharray="6 5" marker-end="url(#ah-fb)"/>'
    )

    # Edge labels (pill-backed so lines never clash with text)
    pills = [
        _edge_pill(384, 133, "experiment proposal", t["edge_label_bg"], t["edge_label_border"], t["ink_2"], 144),
        _edge_pill(816, 133, "load &amp; transfer", t["edge_label_bg"], t["edge_label_border"], t["ink_2"], 124),
        _edge_pill(1032, 226, "reaction observed", t["edge_label_bg"], t["edge_label_border"], t["ink_2"], 134),
        _edge_pill(816, 321, "images &amp; metrics", t["edge_label_bg"], t["edge_label_border"], t["ink_2"], 132),
        _edge_pill(326, 321, "closed-loop learning", t["feedback_bg"], t["feedback_border"], fb, 152),
    ]

    # Subtle status note centered in the middle negative space between row 1 and row 2
    center_note = (
        f'<g opacity="0.9">'
        f'<text x="600" y="229" text-anchor="middle" font-family="{MONO}" font-size="10.5" letter-spacing="1.2" fill="{t["muted"]}">ITERATE  ·  MEASURE  ·  UPDATE MODEL</text>'
        f'</g>'
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Closed-loop autonomous experimentation workflow">
  <defs>
    <marker id="ah-edge" markerWidth="8" markerHeight="8" refX="6.5" refY="4" orient="auto">
      <path d="M0.5,0.8 L7,4 L0.5,7.2 z" fill="{edge}"/>
    </marker>
    <marker id="ah-fb" markerWidth="8.5" markerHeight="8.5" refX="6.5" refY="4.25" orient="auto">
      <path d="M0.5,0.8 L7.5,4.25 L0.5,7.7 z" fill="{fb}"/>
    </marker>
    <pattern id="loopDots" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.85" fill="{t['grid_dot']}" opacity="0.45"/>
    </pattern>
    <clipPath id="loopClip">
      <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16"/>
    </clipPath>
  </defs>

  <g clip-path="url(#loopClip)">
    <rect width="{W}" height="{H}" fill="{t['surface']}"/>
    <rect width="{W}" height="{H}" fill="url(#loopDots)"/>

    <!-- Header bar -->
    <text x="44" y="42" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.3" fill="{t['ink']}">CLOSED-LOOP AUTONOMOUS EXPERIMENTATION</text>

    <!-- Legend (right-aligned) -->
    <line x1="820" y1="38" x2="852" y2="38" stroke="{edge}" stroke-width="1.8" marker-end="url(#ah-edge)"/>
    <text x="862" y="42" font-family="{MONO}" font-size="10.5" fill="{t['muted']}">automation flow</text>
    <line x1="992" y1="38" x2="1024" y2="38" stroke="{fb}" stroke-width="2.0" stroke-dasharray="5 4" marker-end="url(#ah-fb)"/>
    <text x="1034" y="42" font-family="{MONO}" font-size="10.5" fill="{fb}">data feedback</text>

    <line x1="44" y1="56" x2="{W - 44}" y2="56" stroke="{t['border']}" stroke-width="1"/>

    <!-- Subtle inner loop hint -->
    {center_note}

    <!-- Connecting arrows -->
    {a1}
    {a2}
    {a3}
    {a4}
    {a5}

    <!-- Cards -->
    {''.join(card_svgs)}

    <!-- Pill labels -->
    {''.join(pills)}
  </g>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{t['border']}" stroke-width="1"/>
</svg>
'''


# ---------------------------------------------------------------------------
# 3. Tech Stack Grid SVG (1200 x 192)
# ---------------------------------------------------------------------------
def build_tech_stack(t: dict) -> str:
    W, H = 1200, 162
    groups = [
        ("ML &amp; COMPUTATIONAL CHEMISTRY", "ml",   ["Python", "PyTorch", "scikit-learn", "XGBoost", "RDKit", "PySCF"]),
        ("AUTOMATION &amp; COMPUTER VISION", "auto", ["Opentrons OT-2", "6-DoF Robotics", "OpenCV", "In-situ Microscopy"]),
        ("REASONING &amp; OPTIMIZATION",     "ai",   ["LLM Agents", "Causal Inference", "Bayesian Opt.", "SHAP"]),
    ]

    col_w = 388
    col_gap = 18
    start_x = 0
    elems = []

    for idx, (heading, key, items) in enumerate(groups):
        gx = start_x + idx * (col_w + col_gap)
        g = t["chip_groups"][key]
        elems.append(
            f'<rect x="{gx + 0.5}" y="1.5" width="{col_w - 1}" height="158" rx="14" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<circle cx="{gx + 22}" cy="28" r="3.8" fill="{g["dot"]}"/>'
            f'<text x="{gx + 34}" y="32" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="0.9" fill="{t["muted"]}">{heading}</text>'
            f'<line x1="{gx + 18}" y1="46" x2="{gx + col_w - 18}" y2="46" stroke="{t["border"]}" stroke-width="1"/>'
        )
        # Flow-wrap chips inside the card
        cx, cy = gx + 18, 64
        max_x = gx + col_w - 18
        for item in items:
            pw = max(62, int(len(item) * 7.6 + 26))
            if cx + pw > max_x:
                cx = gx + 18
                cy += 38
            elems.append(
                f'<rect x="{cx}" y="{cy}" width="{pw}" height="28" rx="8" fill="{g["bg"]}" stroke="{g["border"]}" stroke-width="1"/>'
                f'<text x="{cx + pw / 2:.1f}" y="{cy + 18}" text-anchor="middle" font-family="{SANS}" '
                f'font-size="12.5" font-weight="600" fill="{g["text"]}">{item}</text>'
            )
            cx += pw + 8

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Technical stack across ML, chemistry, lab automation, and AI reasoning">
  <rect width="{W}" height="{H}" fill="none"/>
  {''.join(elems)}
</svg>
'''


def main() -> None:
    root = Path(__file__).resolve().parent
    out = root / "assets"
    out.mkdir(exist_ok=True)
    for mode, theme in THEMES.items():
        (out / f"hero-{mode}.svg").write_text(build_hero(theme), encoding="utf-8")
        (out / f"closed-loop-{mode}.svg").write_text(build_closed_loop(theme), encoding="utf-8")
        (out / f"tech-stack-{mode}.svg").write_text(build_tech_stack(theme), encoding="utf-8")
    print("Generated:", sorted(os.listdir(out)))


if __name__ == "__main__":
    main()
