#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ui-ux-pro-max code auditor.

Scans source files for accessibility violations, deceptive design patterns,
and humane design issues. Outputs findings with file:line references so the
model can interpret and fix without reading all 56 reference files.

Usage:
    python audit.py <file_or_dir> [<file_or_dir> ...]
    python audit.py src/ --focus deceptive
    python audit.py checkout.tsx --severity critical high
    python audit.py . --format json

Options:
    --focus     Filter by category: accessibility | humane | deceptive | laws | all (default: all)
    --severity  Filter by level: critical | high | medium | all (default: all)
    --format    Output format: text | json (default: text)
    --ext       Comma-separated extensions to scan (default: html,jsx,tsx,vue,svelte,css,js,ts)
    --no-color  Disable ANSI color output
"""

import argparse
import io
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

# Force UTF-8 on Windows consoles so emoji render correctly
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if sys.stderr.encoding and sys.stderr.encoding.lower() != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

# ── locate skill root ──────────────────────────────────────────────────────────
_here = Path(__file__).parent
_skill_root = _here.parent
sys.path.insert(0, str(_here))

from patterns import PATTERNS  # noqa: E402

# ── constants ──────────────────────────────────────────────────────────────────
SEVERITY_ORDER = {"critical": 0, "high": 1, "medium": 2}
SEVERITY_EMOJI = {"critical": "🔴", "high": "🟠", "medium": "🟡"}
CATEGORY_LABEL = {
    "accessibility": "Accessibility",
    "humane": "Humane by Design",
    "deceptive": "Deceptive Design",
    "laws": "Laws of UX",
}
DEFAULT_EXTS = {"html", "jsx", "tsx", "vue", "svelte", "css", "js", "ts"}

# ── ANSI helpers ───────────────────────────────────────────────────────────────
_use_color = True

def _c(code, text):
    if not _use_color:
        return text
    return f"\033[{code}m{text}\033[0m"

RED    = lambda t: _c("31;1", t)
YELLOW = lambda t: _c("33;1", t)
ORANGE = lambda t: _c("33", t)
BOLD   = lambda t: _c("1", t)
DIM    = lambda t: _c("2", t)
CYAN   = lambda t: _c("36", t)


# ── compiled pattern cache ─────────────────────────────────────────────────────
def _compile(pat):
    """Compile pattern dict — adds 'regex' and optionally 'absent_regex' keys."""
    pat = dict(pat)
    pat["regex"] = re.compile(pat["pattern"], re.IGNORECASE)
    if "requires_absent" in pat:
        pat["absent_regex"] = re.compile(pat["requires_absent"], re.IGNORECASE)
    return pat

_COMPILED = [_compile(p) for p in PATTERNS]


# ── file scanner ───────────────────────────────────────────────────────────────
def scan_file(path: Path, focus: set, severity_filter: set) -> list[dict]:
    """Scan a single file; return list of finding dicts."""
    ext = path.suffix.lstrip(".").lower()
    findings = []

    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except Exception as e:
        return [{"error": str(e), "file": str(path)}]

    lines = text.splitlines()

    for pat in _COMPILED:
        # category / severity filters
        if focus and pat["category"] not in focus:
            continue
        if pat["severity"] not in severity_filter:
            continue
        # file type filter
        if ext not in pat["filetypes"]:
            continue
        # requires_absent: skip if the guard is already present in the file
        if "absent_regex" in pat and pat["absent_regex"].search(text):
            continue

        seen_lines = set()
        for i, line in enumerate(lines, 1):
            if pat["regex"].search(line):
                if i in seen_lines:
                    continue
                seen_lines.add(i)
                findings.append({
                    "id": pat["id"],
                    "category": pat["category"],
                    "name": pat["name"],
                    "severity": pat["severity"],
                    "file": str(path),
                    "line": i,
                    "code": line.strip(),
                    "message": pat["message"],
                    "fix": pat["fix"],
                    "reference": pat["reference"],
                })

    # deduplicate: same id + line (can appear from two pattern variants)
    seen = set()
    deduped = []
    for f in findings:
        key = (f["id"], f["file"], f["line"])
        if key not in seen:
            seen.add(key)
            deduped.append(f)

    return deduped


def collect_files(paths: list[str], exts: set) -> list[Path]:
    """Expand file/dir args into a list of files to scan."""
    result = []
    for p in paths:
        path = Path(p)
        if path.is_file():
            if path.suffix.lstrip(".").lower() in exts:
                result.append(path)
        elif path.is_dir():
            for ext in exts:
                result.extend(path.rglob(f"*.{ext}"))
        else:
            print(f"Warning: {p} not found", file=sys.stderr)
    return sorted(set(result))


# ── output formatters ──────────────────────────────────────────────────────────
def _ref_path(reference: str) -> str:
    """Return absolute path to reference file."""
    return str(_skill_root / reference)


def format_text(findings: list[dict], total_files: int) -> str:
    if not findings:
        return (
            f"✅  No issues found across {total_files} file(s).\n"
            "    Run with --focus or --severity to narrow scope."
        )

    by_severity = defaultdict(list)
    for f in findings:
        by_severity[f["severity"]].append(f)

    lines = []
    total = len(findings)
    crit = len(by_severity["critical"])
    high = len(by_severity["high"])
    med  = len(by_severity["medium"])

    lines.append("")
    lines.append(BOLD(f"Audit: {total} finding(s) across {total_files} file(s)"))
    parts = []
    if crit: parts.append(RED(f"{crit} critical"))
    if high: parts.append(ORANGE(f"{high} high"))
    if med:  parts.append(YELLOW(f"{med} medium"))
    lines.append("  " + "  ·  ".join(parts))
    lines.append("")

    for sev in ("critical", "high", "medium"):
        group = by_severity.get(sev, [])
        if not group:
            continue
        emoji = SEVERITY_EMOJI[sev]
        label = sev.upper()
        lines.append(BOLD(f"{emoji}  {label}  ({len(group)})"))
        lines.append("─" * 72)

        for f in group:
            cat_label = CATEGORY_LABEL.get(f["category"], f["category"])
            ref = _ref_path(f["reference"])
            lines.append(
                f"  {CYAN(f['file'])}:{BOLD(str(f['line']))}  "
                f"[{DIM(cat_label)} · {f['name']}]"
            )
            lines.append(f"  {f['message']}")
            lines.append(f"  {DIM('Code:')} {f['code'][:120]}")
            lines.append(f"  {DIM('Fix: ')} {f['fix']}")
            lines.append(f"  {DIM('Ref: ')} {ref}")
            lines.append("")

    return "\n".join(lines)


def format_summary(findings: list[dict], total_files: int) -> str:
    """Grouped summary view — violations ranked by frequency across all files."""
    if not findings:
        return (
            f"✅  No issues found across {total_files} file(s).\n"
            "    Run with --focus or --severity to narrow scope."
        )

    from collections import defaultdict
    by_id   = defaultdict(lambda: {"count": 0, "files": set(), "name": "", "severity": "", "message": ""})
    by_file = defaultdict(int)

    for f in findings:
        eid = f["id"]
        by_id[eid]["count"]   += 1
        by_id[eid]["files"].add(f["file"])
        by_id[eid]["name"]     = f["name"]
        by_id[eid]["severity"] = f["severity"]
        by_id[eid]["message"]  = f["message"]
        by_file[f["file"]]    += 1

    total = len(findings)
    crit  = sum(1 for f in findings if f["severity"] == "critical")
    high  = sum(1 for f in findings if f["severity"] == "high")
    med   = sum(1 for f in findings if f["severity"] == "medium")

    lines = []
    lines.append("")
    lines.append(BOLD(f"Audit summary: {total} finding(s) across {total_files} file(s)"))
    parts = []
    if crit: parts.append(RED(f"{crit} critical"))
    if high: parts.append(ORANGE(f"{high} high"))
    if med:  parts.append(YELLOW(f"{med} medium"))
    if parts:
        lines.append("  " + "  ·  ".join(parts))
    lines.append("")

    lines.append(BOLD("Most common violations (by type):"))
    lines.append("─" * 72)
    sorted_ids = sorted(by_id.items(), key=lambda x: -x[1]["count"])
    for eid, data in sorted_ids[:15]:
        emoji  = SEVERITY_EMOJI.get(data["severity"], "  ")
        nfiles = len(data["files"])
        lines.append(
            f"  {emoji}  {CYAN(eid):<42}  "
            f"{data['count']:>3} finding(s)  in {nfiles} file(s)"
        )
        lines.append(f"      {DIM(data['message'][:80])}")
        lines.append("")

    lines.append(BOLD("Files with most issues:"))
    lines.append("─" * 72)
    sorted_files = sorted(by_file.items(), key=lambda x: -x[1])
    for fpath, count in sorted_files[:10]:
        lines.append(f"  {CYAN(fpath)}  {DIM(str(count) + ' finding(s)')}")

    return "\n".join(lines)


def format_json(findings: list[dict], total_files: int) -> str:
    enriched = []
    for f in findings:
        ef = dict(f)
        ef["reference_path"] = _ref_path(f["reference"])
        enriched.append(ef)
    return json.dumps({
        "total_files": total_files,
        "total_findings": len(findings),
        "by_severity": {
            sev: [f for f in enriched if f["severity"] == sev]
            for sev in ("critical", "high", "medium")
        },
    }, indent=2)


# ── CLI ────────────────────────────────────────────────────────────────────────
def main():
    global _use_color

    parser = argparse.ArgumentParser(
        description="Audit UI code for accessibility, deceptive design, and humane design violations."
    )
    parser.add_argument("paths", nargs="+", help="Files or directories to scan")
    parser.add_argument(
        "--focus",
        nargs="+",
        choices=["accessibility", "humane", "deceptive", "laws", "all"],
        default=["all"],
        help="Filter by category (default: all)",
    )
    parser.add_argument(
        "--severity",
        nargs="+",
        choices=["critical", "high", "medium", "all"],
        default=["all"],
        help="Filter by severity (default: all)",
    )
    parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )
    parser.add_argument(
        "--ext",
        default=",".join(sorted(DEFAULT_EXTS)),
        help="Comma-separated file extensions to scan",
    )
    parser.add_argument("--no-color", action="store_true", help="Disable ANSI color")
    parser.add_argument("--summary", action="store_true", help="Show grouped summary by violation type instead of per-finding detail")
    args = parser.parse_args()

    if args.no_color or not sys.stdout.isatty():
        _use_color = False

    focus = set() if "all" in args.focus else set(args.focus)
    severity_filter = set(SEVERITY_ORDER.keys()) if "all" in args.severity else set(args.severity)
    exts = {e.strip().lstrip(".") for e in args.ext.split(",")}

    files = collect_files(args.paths, exts)
    if not files:
        print("No matching files found.", file=sys.stderr)
        sys.exit(0)

    all_findings = []
    for f in files:
        all_findings.extend(scan_file(f, focus, severity_filter))

    # sort: severity → file → line
    all_findings.sort(key=lambda x: (
        SEVERITY_ORDER.get(x.get("severity", "medium"), 99),
        x.get("file", ""),
        x.get("line", 0),
    ))

    if args.format == "json":
        print(format_json(all_findings, len(files)))
    elif args.summary:
        print(format_summary(all_findings, len(files)))
    else:
        print(format_text(all_findings, len(files)))

    # exit 1 if any critical findings (useful in CI)
    if any(f.get("severity") == "critical" for f in all_findings):
        sys.exit(1)


if __name__ == "__main__":
    main()
