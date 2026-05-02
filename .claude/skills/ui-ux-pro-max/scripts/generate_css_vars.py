#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Extract design tokens from DESIGN.md → CSS custom properties + optional Tailwind extend snippet.

Usage:
    python generate_css_vars.py DESIGN.md
    python generate_css_vars.py DESIGN.md --out design-tokens.css
    python generate_css_vars.py DESIGN.md --tailwind
    python generate_css_vars.py DESIGN.md --out design-tokens.css --tailwind
"""
import argparse
import io
import re
import sys
from pathlib import Path

if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

HEX_RE = re.compile(r"#([0-9A-Fa-f]{3,6})\b")
SPACING_ROW = re.compile(r"\|\s*`(space-\w+)`\s*\|\s*`(\d+px)`")
SHADOW_ROW  = re.compile(r"\|\s*\d+\s*[—\-–]\s*(\w+)\s*\|[^|]+\|\s*`([^`]+)`")
FONT_LINE   = re.compile(r"\*\*(Display|Heading|Body|Mono)[^:]*:\*\*\s+`([^`]+)`", re.IGNORECASE)


SECTION_PREFIX = {
    "primary":   "color-brand-primary",
    "secondary": "color-brand-secondary",
    "surface":   "color-surface",
    "text":      "color-text",
    "accent":    "color-accent",
    "cta":       "color-cta",
    "borders & dividers": "color-border",
    "borders":   "color-border",
    "semantic":  "color-semantic",
}


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def parse(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    colors, shadows, fonts, spacing = {}, {}, {}, {}
    current = None

    for line in text.splitlines():
        h3 = re.match(r"^### (.+)", line)
        if h3:
            current = h3.group(1).lower().strip()
            continue

        # Named color: **Role Name** (`#hex`): description
        cm = re.match(r"[-*]\s+\*\*([^`*\n]+)\*\*\s+\(`(#[0-9A-Fa-f]{3,6})`\)", line)
        if cm and current and "shadow" not in current:
            role = cm.group(1).strip()
            hex_val = cm.group(2)
            prefix = next((v for k, v in SECTION_PREFIX.items() if k in (current or "")), "color")
            var = f"{prefix}-{slugify(role)}"
            colors[var] = hex_val

        # Spacing table row
        sm = SPACING_ROW.match(line)
        if sm:
            spacing[sm.group(1)] = sm.group(2)

        # Shadow table row
        shm = SHADOW_ROW.match(line)
        if shm and ("rgba" in shm.group(2) or "px" in shm.group(2)):
            name = slugify(shm.group(1))
            shadows[f"shadow-{name}"] = shm.group(2)

        # Font families
        fm = FONT_LINE.search(line)
        if fm:
            role = fm.group(1).lower()
            font = fm.group(2).split(",")[0].strip().strip("'\"")
            fonts[f"font-{role}"] = font

    return {"colors": colors, "shadows": shadows, "fonts": fonts, "spacing": spacing}


def to_css(tokens: dict, project: str) -> str:
    out = [f"/* Design tokens — {project} — generated from DESIGN.md */", "", ":root {"]

    if tokens["colors"]:
        out.append("  /* Colors */")
        for var, val in tokens["colors"].items():
            out.append(f"  --{var}: {val};")

    if tokens["shadows"]:
        out.append("")
        out.append("  /* Shadows */")
        for var, val in tokens["shadows"].items():
            out.append(f"  --{var}: {val};")

    if tokens["fonts"]:
        out.append("")
        out.append("  /* Typography */")
        for var, val in tokens["fonts"].items():
            out.append(f"  --{var}: '{val}', system-ui, sans-serif;")

    if tokens["spacing"]:
        out.append("")
        out.append("  /* Spacing */")
        for var, val in tokens["spacing"].items():
            out.append(f"  --{var}: {val};")

    out.append("}")
    return "\n".join(out)


def to_tailwind(tokens: dict) -> str:
    out = ["// Paste inside tailwind.config.js → theme → extend", "extend: {"]
    if tokens["colors"]:
        out.append("  colors: {")
        for var, val in tokens["colors"].items():
            out.append(f"    '{var}': 'var(--{var})',  // {val}")
        out.append("  },")
    if tokens["fonts"]:
        out.append("  fontFamily: {")
        for var in tokens["fonts"]:
            out.append(f"    '{var}': ['var(--{var})'],")
        out.append("  },")
    out.append("}")
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description="Extract design tokens from DESIGN.md")
    parser.add_argument("design_md", help="Path to DESIGN.md")
    parser.add_argument("--out", help="Write CSS to this file (default: stdout)")
    parser.add_argument("--tailwind", action="store_true",
                        help="Print Tailwind extend snippet after CSS")
    args = parser.parse_args()

    path = Path(args.design_md)
    if not path.exists():
        print(f"Error: {path} not found", file=sys.stderr)
        sys.exit(1)

    text = path.read_text(encoding="utf-8", errors="replace")
    pm = re.search(r"^project:\s*(.+)$", text, re.MULTILINE)
    project = pm.group(1).strip() if pm else path.stem

    tokens = parse(path)
    css = to_css(tokens, project)
    n = len(tokens["colors"])

    if args.out:
        Path(args.out).write_text(css + "\n", encoding="utf-8")
        print(f"✓ {n} color tokens + {len(tokens['shadows'])} shadows → {args.out}")
    else:
        print(css)

    if args.tailwind:
        print("\n" + to_tailwind(tokens))


if __name__ == "__main__":
    main()
