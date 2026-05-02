#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PostToolUse hook — auto-runs audit.py on written UI files.

Receives Write tool call data via stdin as JSON (Claude Code hook format).
Prints critical/high audit findings immediately after code is written.

Setup in .claude/settings.json:
{
  "hooks": {
    "PostToolUse": [{
      "matcher": "Write",
      "hooks": [{
        "type": "command",
        "command": "python /ABSOLUTE/PATH/TO/post_write_audit.py"
      }]
    }]
  }
}

Replace /ABSOLUTE/PATH/TO/ with the actual path to this script.
"""
import json
import subprocess
import sys
from pathlib import Path

UI_EXTS = {".tsx", ".jsx", ".ts", ".js", ".vue", ".svelte", ".css", ".html"}


def main():
    # Read hook payload from stdin
    try:
        raw = sys.stdin.read()
        data = json.loads(raw) if raw.strip() else {}
    except Exception:
        sys.exit(0)

    tool_name  = data.get("tool_name", "")
    tool_input = data.get("tool_input", {})

    if tool_name != "Write":
        sys.exit(0)

    file_path = tool_input.get("file_path", "")
    if not file_path:
        sys.exit(0)

    path = Path(file_path)
    if path.suffix.lower() not in UI_EXTS:
        sys.exit(0)

    if not path.exists():
        sys.exit(0)

    # audit.py lives alongside this script
    audit_py = Path(__file__).parent / "audit.py"
    if not audit_py.exists():
        sys.exit(0)

    result = subprocess.run(
        [
            sys.executable, str(audit_py),
            str(path),
            "--severity", "critical", "high",
            "--no-color",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )

    output = (result.stdout or "").strip()
    # Only surface if there are real findings (exit 1 = critical found)
    if result.returncode != 0 or ("finding" in output and "0 finding" not in output):
        print(f"\n⚠ [ui-ux-pro-max audit] {path.name}")
        print(output[:2000])  # cap to avoid flooding context


if __name__ == "__main__":
    main()
