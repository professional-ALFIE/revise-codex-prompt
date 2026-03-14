#!/usr/bin/env python3
from __future__ import annotations

import difflib
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OLD_PATH = ROOT / "prompts" / "gpt-5.4-developer-past.md"
NEW_PATH = ROOT.parent / "gpt-5.4-prompt-revised-by-alfie.md"
README_PATH = ROOT.parent / "README.md"
HTML_PATH = ROOT / "index.html"


def fence(text: str, language: str = "") -> str:
    block = text.rstrip("\n")
    return f"````{language}\n{block}\n````"


def build_unified_diff(old_text: str, new_text: str) -> str:
    lines = list(
        difflib.unified_diff(
            old_text.splitlines(),
            new_text.splitlines(),
            fromfile=OLD_PATH.name,
            tofile=NEW_PATH.name,
            lineterm="",
            n=3,
        )
    )
    return "\n".join(lines) if lines else "No differences found."


def build_readme(old_text: str, new_text: str, diff_text: str) -> str:
    return f'''# Unified Diff

```diff
{diff_text}
```
'''


def classify_diff_line(line: str) -> str:
    if line.startswith("@@"):
        return "hunk"
    if line.startswith("+++") or line.startswith("---"):
        return "file"
    if line.startswith("+"):
        return "added"
    if line.startswith("-"):
        return "removed"
    return "context"


def render_diff_html(diff_text: str) -> str:
    rows: list[str] = []
    for raw_line in diff_text.splitlines() or ["No differences found."]:
        line_class = classify_diff_line(raw_line)
        rows.append(f'<div class="diff-line {line_class}">{html.escape(raw_line) or "&nbsp;"}</div>')
    return "\n".join(rows)


def build_html(old_text: str, new_text: str, diff_text: str) -> str:
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Unified Diff</title>
  <style>
    :root {{
      --bg: #0d1117;
      --panel: #161b22;
      --border: #30363d;
      --text: #c9d1d9;
      --added: #0f5323;
      --removed: #5a1f1f;
      --hunk: #1f2a44;
      --file: #22272e;
    }}

    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      padding: 32px;
      background: var(--bg);
      color: var(--text);
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, monospace;
      line-height: 1.5;
    }}

    h1 {{ margin: 0 0 16px; }}
    .section {{
      border: 1px solid var(--border);
      border-radius: 12px;
      overflow: hidden;
      background: var(--panel);
    }}
    .section-title {{
      padding: 14px 16px;
      border-bottom: 1px solid var(--border);
      font-size: 14px;
      background: #11161d;
    }}
    .diff {{ padding: 10px 0; }}
    .diff-line {{
      padding: 2px 16px;
      white-space: pre-wrap;
      word-break: break-word;
      overflow-wrap: anywhere;
    }}
    .diff-line.added {{ background: var(--added); }}
    .diff-line.removed {{ background: var(--removed); }}
    .diff-line.hunk {{ background: var(--hunk); color: #9ecbff; }}
    .diff-line.file {{ background: var(--file); color: #d2a8ff; }}
  </style>
</head>
<body>
  <h1>Unified Diff</h1>
  <section class="section">
    <div class="section-title">Unified Diff</div>
    <div class="diff">
      {render_diff_html(diff_text)}
    </div>
  </section>
</body>
</html>'''


def main() -> None:
    old_text = OLD_PATH.read_text(encoding="utf-8")
    new_text = NEW_PATH.read_text(encoding="utf-8")
    diff_text = build_unified_diff(old_text, new_text)
    README_PATH.write_text(build_readme(old_text, new_text, diff_text), encoding="utf-8")
    HTML_PATH.write_text(build_html(old_text, new_text, diff_text), encoding="utf-8")


if __name__ == "__main__":
    main()
