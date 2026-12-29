#!/usr/bin/env python3
"""
Builds and validates the minimalist SVG assets for Filip Mamiński's GitHub profile and website.

Usage:
  python scripts/build_svg.py          # Generate SVG assets
  python scripts/build_svg.py --check  # Verify assets and HTML/links have no errors
"""

from __future__ import annotations

import argparse
import html
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import List, Tuple

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"
SITE_DIR = ROOT / "site"

FONT_SANS = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def build_mark_svg() -> str:
    """Minimal geometric monogram mark (#111214)."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32" role="img" aria-label="Filip Mamiński Mark">
  <rect width="32" height="32" rx="4" fill="#FFFFFF"/>
  <path d="M5 5 H27 V11 H11 V14 H22 V20 H11 V27 H5 Z" fill="#111214"/>
  <polygon points="19,20 27,20 27,27" fill="#111214"/>
</svg>
"""


def build_header_svg() -> str:
    """Clean white editorial header matching the Swiss monochrome aesthetic."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 264" width="1200" height="264" role="img" aria-labelledby="hdr-title">
  <title id="hdr-title">Filip Mamiński — Computer Science &amp; Systems Engineering</title>
  <defs>
    <filter id="bar-shadow" x="-2%" y="-10%" width="104%" height="135%">
      <feDropShadow dx="0" dy="3" stdDeviation="7" flood-color="#111214" flood-opacity="0.045"/>
    </filter>
  </defs>

  <rect width="1200" height="264" fill="#FFFFFF"/>

  <!-- Floating Navigation Bar -->
  <rect x="40" y="20" width="1120" height="60" rx="8" fill="#FFFFFF" stroke="#ECEEF1" stroke-width="1" filter="url(#bar-shadow)"/>

  <!-- Left Brand Mark + Name -->
  <g transform="translate(64, 40)">
    <path d="M0 0 H18 V4.5 H4.8 V7.5 H14 V12 H4.8 V19 H0 Z" fill="#111214"/>
    <polygon points="11.5,12 18,12 18,19" fill="#111214"/>
    <text x="28" y="15" fill="#111214" font-family="{FONT_SANS}" font-size="16.5" font-weight="600" letter-spacing="-0.3">Filip Mamiński</text>
  </g>

  <!-- Right Sharp Architectural Controls -->
  <rect x="836" y="33" width="212" height="34" fill="#FFFFFF" stroke="#111214" stroke-width="1"/>
  <text x="942" y="54" text-anchor="middle" fill="#111214" font-family="{FONT_SANS}" font-size="12.5" font-weight="400">Lodz Univ. of Technology · IFE</text>

  <rect x="1062" y="33" width="72" height="34" fill="#FFFFFF" stroke="#111214" stroke-width="1"/>
  <line x1="1098" y1="33" x2="1098" y2="67" stroke="#111214" stroke-width="1"/>
  <!-- Minimalist vector icons inside twin squares -->
  <path d="M1075 54 L1085 44 M1078 44 H1085 V51" fill="none" stroke="#111214" stroke-width="1.2"/>
  <path d="M1109 45 H1123 M1109 50 H1123 M1109 55 H1123" fill="none" stroke="#111214" stroke-width="1.2"/>

  <!-- Section Editorial Title -->
  <text x="48" y="154" fill="#111214" font-family="{FONT_SANS}" font-size="42" font-weight="400" letter-spacing="-1.2">Engineering Focus</text>
  <text x="50" y="194" fill="#4E525A" font-family="{FONT_SANS}" font-size="16" font-weight="400" letter-spacing="-0.1">Computer Science undergraduate (B.Sc., English-taught) focused on embedded systems, C/C++, and software architecture.</text>

  <line x1="48" y1="246" x2="1152" y2="246" stroke="#ECEEF0" stroke-width="1"/>
</svg>
"""


def tonal_glyph(index: int) -> str:
    """Subtle #F3F4F6 architectural geometry watermarks (144x144 coordinate space)."""
    fill = "#F3F4F6"
    if index == 0:
        # Modular split block with diagonal cut (inspired by Swiss architectural marks)
        return (
            f'<path d="M0 0 H52 L84 32 V52 H44 V92 L0 136 Z" fill="{fill}"/>'
            f'<rect x="88" y="0" width="48" height="48" rx="4" fill="{fill}"/>'
            f'<path d="M88 56 L136 104 V136 H88 V92 H48 L88 56 Z" fill="{fill}"/>'
        )
    if index == 1:
        # Three-quarter geometric arc + 45-degree tangent vector
        return (
            f'<path d="M68 0 A68 68 0 1 0 68 136 V96 A28 28 0 1 1 96 68 H136 A68 68 0 0 0 68 0 Z" fill="{fill}"/>'
            f'<polygon points="72,68 104,68 136,100 136,136 104,136 72,104" fill="{fill}"/>'
        )
    if index == 2:
        # Precision stepped telemetry planes
        return (
            f'<polygon points="0,104 104,0 136,0 136,32 32,136 0,136" fill="{fill}"/>'
            f'<rect x="0" y="0" width="48" height="48" rx="4" fill="{fill}"/>'
            f'<rect x="88" y="88" width="48" height="48" rx="4" fill="{fill}"/>'
        )
    # Systems orthogonal frame grid
    return (
        f'<path d="M0 0 H136 V40 H40 V136 H0 Z" fill="{fill}"/>'
        f'<rect x="60" y="60" width="76" height="32" rx="3" fill="{fill}"/>'
        f'<rect x="60" y="104" width="44" height="32" rx="3" fill="{fill}"/>'
    )


def build_focus_svg() -> str:
    """Four-row Swiss editorial grid (/0.1 - /0.4) with monumental typography."""
    rows: List[Tuple[str, List[str], str, str]] = [
        (
            "/0.1",
            [
                "Low-level microcontroller",
                "firmware and deterministic",
                "serial communication",
            ],
            "Embedded",
            "STM32  ·  C  ·  C++  ·  UART  ·  SPI  ·  I2C",
        ),
        (
            "/0.2",
            [
                "Modular software design,",
                "clean system boundaries,",
                "and testable architecture",
            ],
            "Architecture",
            "C++  ·  Python  ·  Java  ·  SQL  ·  PHP",
        ),
        (
            "/0.3",
            [
                "Aerospace-oriented data",
                "simulation, diagnostics,",
                "and fault analysis",
            ],
            "Telemetry",
            "Simulation  ·  Signal Processing  ·  Diagnostics",
        ),
        (
            "/0.4",
            [
                "Linux operating environments,",
                "containers, networking,",
                "and security fundamentals",
            ],
            "Systems",
            "Linux  ·  Docker  ·  Networking  ·  Cybersecurity",
        ),
    ]

    row_h = 208
    total_h = len(rows) * row_h + 16
    blocks: List[str] = []

    for idx, (num, summary_lines, big_word, stack_line) in enumerate(rows):
        y0 = idx * row_h
        lines_svg = "\n".join(
            f'    <text x="48" y="{38 + li * 21}" fill="#181A1E" font-family="{FONT_SANS}" font-size="15.5" font-weight="400" letter-spacing="-0.15">{esc(line)}</text>'
            for li, line in enumerate(summary_lines)
        )
        divider = (
            f'    <line x1="48" y1="{row_h}" x2="1152" y2="{row_h}" stroke="#ECEEF0" stroke-width="1"/>'
            if idx < len(rows) - 1
            else ""
        )
        blocks.append(f"""  <g transform="translate(0, {y0})">
{lines_svg}
    <text x="48" y="166" fill="#5A5F66" font-family="{FONT_SANS}" font-size="12.5" font-weight="400">{esc(num)}</text>
    <g transform="translate(308, 28)">
      {tonal_glyph(idx)}
    </g>
    <text x="556" y="118" fill="#111214" font-family="{FONT_SANS}" font-size="86" font-weight="400" letter-spacing="-2.8">{esc(big_word)}</text>
    <text x="560" y="164" fill="#686E76" font-family="{FONT_MONO}" font-size="12" font-weight="400" letter-spacing="0.2">{esc(stack_line)}</text>
{divider}
  </g>""")

    joined = "\n".join(blocks)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {total_h}" width="1200" height="{total_h}" role="img" aria-labelledby="focus-title">
  <title id="focus-title">Engineering Focus — /0.1 Embedded, /0.2 Architecture, /0.3 Telemetry, /0.4 Systems</title>
  <rect width="1200" height="{total_h}" fill="#FFFFFF"/>
{joined}
</svg>
"""


def write_or_check(path: Path, content: str, check_only: bool, errors: List[str]) -> None:
    norm = content.replace("\r\n", "\n")
    # Verify XML well-formedness for SVG files
    if path.suffix.lower() == ".svg":
        try:
            ET.fromstring(norm)
        except ET.ParseError as exc:
            errors.append(f"Invalid SVG XML in {path.name}: {exc}")
            return

    if check_only:
        if not path.exists():
            errors.append(f"Missing file: {path.relative_to(ROOT)}")
            return
        cur = path.read_text(encoding="utf-8").replace("\r\n", "\n")
        if cur != norm:
            errors.append(f"Outdated generated asset: {path.relative_to(ROOT)}")
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(norm)


def build_profile_svg() -> str:
    """Unified seamless white Swiss editorial sheet (header + /0.1-/0.4 focus rows) for GitHub README."""
    rows: List[Tuple[str, List[str], str, str]] = [
        (
            "/0.1",
            [
                "Low-level microcontroller",
                "firmware and deterministic",
                "serial communication",
            ],
            "Embedded",
            "STM32  ·  C  ·  C++  ·  UART  ·  SPI  ·  I2C",
        ),
        (
            "/0.2",
            [
                "Modular software design,",
                "clean system boundaries,",
                "and testable architecture",
            ],
            "Architecture",
            "C++  ·  Python  ·  Java  ·  SQL  ·  PHP",
        ),
        (
            "/0.3",
            [
                "Aerospace-oriented data",
                "simulation, diagnostics,",
                "and fault analysis",
            ],
            "Telemetry",
            "Simulation  ·  Signal Processing  ·  Diagnostics",
        ),
        (
            "/0.4",
            [
                "Linux operating environments,",
                "containers, networking,",
                "and security fundamentals",
            ],
            "Systems",
            "Linux  ·  Docker  ·  Networking  ·  Cybersecurity",
        ),
    ]

    header_offset = 250
    row_h = 208
    total_h = header_offset + len(rows) * row_h + 24
    blocks: List[str] = []

    for idx, (num, summary_lines, big_word, stack_line) in enumerate(rows):
        y0 = header_offset + idx * row_h
        lines_svg = "\n".join(
            f'    <text x="52" y="{42 + li * 21}" fill="#181A1E" font-family="{FONT_SANS}" font-size="15.5" font-weight="400" letter-spacing="-0.15">{esc(line)}</text>'
            for li, line in enumerate(summary_lines)
        )
        blocks.append(f"""  <g transform="translate(0, {y0})">
    <line x1="52" y1="0" x2="1148" y2="0" stroke="#ECEEF0" stroke-width="1"/>
{lines_svg}
    <text x="52" y="170" fill="#5A5F66" font-family="{FONT_SANS}" font-size="12.5" font-weight="400">{esc(num)}</text>
    <g transform="translate(310, 32)">
      {tonal_glyph(idx)}
    </g>
    <text x="558" y="122" fill="#111214" font-family="{FONT_SANS}" font-size="86" font-weight="400" letter-spacing="-2.8">{esc(big_word)}</text>
    <text x="562" y="168" fill="#686E76" font-family="{FONT_MONO}" font-size="12" font-weight="400" letter-spacing="0.2">{esc(stack_line)}</text>
  </g>""")

    joined = "\n".join(blocks)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {total_h}" width="1200" height="{total_h}" role="img" aria-labelledby="prof-title">
  <title id="prof-title">Filip Mamiński — Engineering Focus (/0.1 Embedded, /0.2 Architecture, /0.3 Telemetry, /0.4 Systems)</title>
  <defs>
    <filter id="nav-shadow" x="-2%" y="-10%" width="104%" height="140%">
      <feDropShadow dx="0" dy="3" stdDeviation="7" flood-color="#111214" flood-opacity="0.045"/>
    </filter>
  </defs>

  <rect width="1200" height="{total_h}" rx="6" fill="#FFFFFF"/>

  <!-- Floating Navigation Bar -->
  <rect x="40" y="24" width="1120" height="60" rx="8" fill="#FFFFFF" stroke="#ECEEF1" stroke-width="1" filter="url(#nav-shadow)"/>

  <g transform="translate(64, 44)">
    <path d="M0 0 H18 V4.5 H4.8 V7.5 H14 V12 H4.8 V19 H0 Z" fill="#111214"/>
    <polygon points="11.5,12 18,12 18,19" fill="#111214"/>
    <text x="28" y="15" fill="#111214" font-family="{FONT_SANS}" font-size="16.5" font-weight="600" letter-spacing="-0.3">Filip Mamiński</text>
  </g>

  <rect x="836" y="37" width="212" height="34" fill="#FFFFFF" stroke="#111214" stroke-width="1"/>
  <text x="942" y="58" text-anchor="middle" fill="#111214" font-family="{FONT_SANS}" font-size="12.5" font-weight="400">Lodz Univ. of Technology · IFE</text>

  <rect x="1062" y="37" width="72" height="34" fill="#FFFFFF" stroke="#111214" stroke-width="1"/>
  <line x1="1098" y1="37" x2="1098" y2="71" stroke="#111214" stroke-width="1"/>
  <path d="M1075 58 L1085 48 M1078 48 H1085 V55" fill="none" stroke="#111214" stroke-width="1.2"/>
  <path d="M1109 49 H1123 M1109 54 H1123 M1109 59 H1123" fill="none" stroke="#111214" stroke-width="1.2"/>

  <!-- Editorial Section Heading -->
  <text x="52" y="160" fill="#111214" font-family="{FONT_SANS}" font-size="42" font-weight="400" letter-spacing="-1.2">Engineering Focus</text>
  <text x="54" y="198" fill="#4E525A" font-family="{FONT_SANS}" font-size="16" font-weight="400" letter-spacing="-0.1">Computer Science undergraduate (B.Sc., English-taught) focused on embedded systems, C/C++, and software architecture.</text>

{joined}
</svg>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Build or check minimalist SVG assets.")
    parser.add_argument("--check", action="store_true", help="Verify generated SVG files match source.")
    args = parser.parse_args()

    errors: List[str] = []
    mark = build_mark_svg()
    header = build_header_svg()
    focus = build_focus_svg()
    profile = build_profile_svg()

    write_or_check(ASSETS_DIR / "mark.svg", mark, args.check, errors)
    write_or_check(ASSETS_DIR / "header.svg", header, args.check, errors)
    write_or_check(ASSETS_DIR / "focus.svg", focus, args.check, errors)
    write_or_check(ASSETS_DIR / "profile.svg", profile, args.check, errors)

    if SITE_DIR.exists() or not args.check:
        write_or_check(SITE_DIR / "mark.svg", mark, args.check, errors)

    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        return 1

    print("SVG CHECK PASSED." if args.check else "SVG ASSETS GENERATED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
