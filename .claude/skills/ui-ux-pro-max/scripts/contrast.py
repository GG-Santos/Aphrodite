#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WCAG contrast ratio calculator.

Usage:
    python contrast.py "#64748B" "#FFFFFF"
    python contrast.py DESIGN.md          # check all text/surface pairs
    python contrast.py --list "#1E293B" "#F8FAFC" "#2563EB"  # all permutations

Exit code 1 if any AA failure found (CI-safe).
"""
import argparse
import io
import re
import sys
from pathlib import Path

if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if sys.stderr.encoding and sys.stderr.encoding.lower() != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

HEX_RE = re.compile(r"#([0-9A-Fa-f]{3}){1,2}\b")


def hex_to_rgb(h: str) -> tuple:
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def linearize(c: int) -> float:
    v = c / 255.0
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def luminance(h: str) -> float:
    r, g, b = hex_to_rgb(h)
    return 0.2126 * linearize(r) + 0.7152 * linearize(g) + 0.0722 * linearize(b)


def contrast(fg: str, bg: str) -> float:
    l1, l2 = luminance(fg), luminance(bg)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def wcag(ratio: float) -> dict:
    return {
        "aa_normal":  ratio >= 4.5,
        "aaa_normal": ratio >= 7.0,
        "aa_large":   ratio >= 3.0,
        "aaa_large":  ratio >= 4.5,
    }


def format_pair(fg: str, bg: str, label: str = "") -> tuple:
    """Returns (line_str, passed_aa)."""
    try:
        r = contrast(fg, bg)
        w = wcag(r)
        aa  = "✓ AA"    if w["aa_normal"]  else "✗ AA"
        aaa = "✓ AAA"   if w["aaa_normal"] else "✗ AAA"
        lg  = "✓ AA-lg" if w["aa_large"]   else "✗ AA-lg"
        tag = f"  [{label}]" if label else ""
        fail = "  ← FAIL" if not w["aa_normal"] else ""
        line = f"{fg:<9}  {bg:<9}  {r:5.2f}:1   {aa}  {aaa}  {lg}{tag}{fail}"
        return line, w["aa_normal"]
    except Exception as e:
        return f"{fg} / {bg}  ERROR: {e}", True


def extract_pairs_from_design_md(path: Path):
    """Yield (fg_hex, bg_hex, label) from DESIGN.md color sections."""
    text = path.read_text(encoding="utf-8", errors="replace")
    text_colors, bg_colors = [], []
    current = None

    for line in text.splitlines():
        h3 = re.match(r"^### (.+)", line)
        if h3:
            current = h3.group(1).lower()
            continue
        names  = re.findall(r"\*\*([^`*\n]+)\*\*", line)
        hexes  = HEX_RE.findall(line)
        label  = names[0].strip() if names else current or "?"
        for raw_h in hexes:
            h = f"#{raw_h}"
            if current and ("text" in current or "primary text" in current):
                text_colors.append((h, label))
            elif current and ("surface" in current or "background" in current):
                bg_colors.append((h, label))

    # Cross-product text × surface
    for (fg, fl) in text_colors:
        for (bg, bl) in bg_colors:
            yield fg, bg, f"{fl} on {bl}"

    # Fallback: if no structured pairs, yield nothing (caller handles)


def main():
    parser = argparse.ArgumentParser(description="WCAG contrast ratio checker")
    parser.add_argument("colors", nargs="*",
                        help="Two hex colors (FG BG) or path to DESIGN.md")
    parser.add_argument("--list", nargs="+",
                        help="Check all permutations from a list of hex colors")
    parser.add_argument("--fail-only", action="store_true",
                        help="Only show AA failures")
    args = parser.parse_args()

    any_fail = False
    rows = []

    if args.list:
        hexes = args.list
        for i, fg in enumerate(hexes):
            for j, bg in enumerate(hexes):
                if i != j:
                    line, passed = format_pair(fg, bg)
                    if not passed:
                        any_fail = True
                    if not args.fail_only or not passed:
                        rows.append(line)

    elif args.colors and len(args.colors) == 1:
        path = Path(args.colors[0])
        if not path.exists():
            print(f"Error: {path} not found", file=sys.stderr)
            sys.exit(1)
        pairs = list(extract_pairs_from_design_md(path))
        if not pairs:
            print(f"No color pairs parsed from {path}.", file=sys.stderr)
            print("Try: python contrast.py '#fg' '#bg'")
            sys.exit(0)
        print(f"Checking {len(pairs)} text/surface pairs from {path.name}:\n")
        for fg, bg, label in pairs:
            line, passed = format_pair(fg, bg, label)
            if not passed:
                any_fail = True
            if not args.fail_only or not passed:
                rows.append(line)

    elif args.colors and len(args.colors) >= 2:
        fg, bg = args.colors[0], args.colors[1]
        line, passed = format_pair(fg, bg)
        if not passed:
            any_fail = True
        rows.append(line)

    else:
        parser.print_help()
        sys.exit(0)

    for r in rows:
        print(r)

    if rows:
        print()
    if any_fail:
        print("✗ One or more pairs fail WCAG AA (4.5:1 normal text, 3.0:1 large text)")
        sys.exit(1)
    else:
        print("✓ All pairs pass WCAG AA")


if __name__ == "__main__":
    main()
