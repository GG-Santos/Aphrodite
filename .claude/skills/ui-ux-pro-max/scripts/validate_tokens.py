#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Check source files for hardcoded hex values not in the project's design system.

Usage:
    python validate_tokens.py DESIGN.md src/
    python validate_tokens.py DESIGN.md src/components/Button.tsx
    python validate_tokens.py design-tokens.css src/   # use generated CSS vars file

Exit code 1 if violations found (CI-safe).
"""
import argparse
import io
import re
import sys
from collections import defaultdict
from pathlib import Path

if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if sys.stderr.encoding and sys.stderr.encoding.lower() != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

DEFAULT_EXTS = {"tsx", "jsx", "ts", "js", "vue", "svelte", "css", "html"}
HEX_RE = re.compile(r"#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b")

# Lines matching these patterns are skipped (CSS var declarations, comments)
SKIP_RE = re.compile(r"^\s*(--|/[/*]|#\s)")


def normalize(h: str) -> str:
    h = h.lstrip("#").lower()
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return f"#{h}"


def load_tokens(source: Path) -> set:
    text = source.read_text(encoding="utf-8", errors="replace")
    return {normalize(f"#{m}") for m in HEX_RE.findall(text)}


def scan_file(path: Path, tokens: set) -> list:
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception:
        return []

    findings = []
    for i, line in enumerate(lines, 1):
        # Skip CSS variable declarations and comment lines
        if SKIP_RE.match(line):
            continue
        # Skip if this part of line is in a comment
        stripped = re.sub(r"//.*$", "", line)
        stripped = re.sub(r"/\*.*?\*/", "", stripped)
        for m in HEX_RE.finditer(stripped):
            norm = normalize(f"#{m.group(1)}")
            if norm not in tokens:
                findings.append({
                    "file": str(path),
                    "line": i,
                    "hex": norm,
                    "code": line.strip()[:100],
                })
    return findings


def collect_files(paths: list, exts: set) -> list:
    result = []
    for p in paths:
        path = Path(p)
        if path.is_file():
            if path.suffix.lstrip(".") in exts:
                result.append(path)
        elif path.is_dir():
            for ext in exts:
                result.extend(path.rglob(f"*.{ext}"))
    return sorted(set(result))


def main():
    parser = argparse.ArgumentParser(
        description="Check source files for hex values not in design system"
    )
    parser.add_argument("design_source",
                        help="DESIGN.md or design-tokens.css (token source)")
    parser.add_argument("paths", nargs="+", help="Files or directories to scan")
    parser.add_argument("--ext", default=",".join(sorted(DEFAULT_EXTS)))
    args = parser.parse_args()

    source = Path(args.design_source)
    if not source.exists():
        print(f"Error: {source} not found", file=sys.stderr)
        sys.exit(1)

    tokens = load_tokens(source)
    exts = {e.strip().lstrip(".") for e in args.ext.split(",")}
    files = collect_files(args.paths, exts)

    all_findings = []
    for f in files:
        all_findings.extend(scan_file(f, tokens))

    if not all_findings:
        print(f"✓ No off-system hex values in {len(files)} file(s). ({len(tokens)} tokens loaded)")
        sys.exit(0)

    by_hex = defaultdict(list)
    for f in all_findings:
        by_hex[f["hex"]].append(f)

    print(f"\nOff-system hex values: {len(all_findings)} occurrence(s) across {len(files)} file(s)\n")
    print(f"{'Value':<12}  {'Count':>5}  First location")
    print("─" * 60)
    for hex_val, items in sorted(by_hex.items(), key=lambda x: -len(x[1])):
        first = items[0]
        print(f"{hex_val:<12}  {len(items):>5}  {first['file']}:{first['line']}")
        print(f"{'':12}  {'':>5}  {first['code'][:60]}")

    print(f"\nToken source: {source} ({len(tokens)} tokens)")
    print("Fix: replace raw hex with CSS variables (run generate_css_vars.py first)")
    sys.exit(1)


if __name__ == "__main__":
    main()
