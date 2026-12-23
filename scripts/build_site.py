#!/usr/bin/env python3
"""Build a fast, zero-dependency static HTML documentation site from Markdown."""

from __future__ import annotations

import html
import json
import os
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
OUT_DIR = ROOT / "site"
SITE_URL = "https://redcode-docs.netlify.app"
REPO_URL = "https://github.com/red-code-cli/redcodecli"
DOCS_REPO_URL = "https://github.com/red-code-cli/redcode-docs"
REDCODE_VERSION = "2.6.0"
BUILD_DATE = datetime.now(timezone.utc).strftime("%Y-%m-%d")
GSC_VERIFICATION = os.environ.get("GSC_VERIFICATION", "7DSAh1mScvsPquHmPYGdvwdsNh6ZRRWQO06CZdfEyMU").strip()
RAW_PREFIX = "https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/"

FAVICON_SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="15" fill="#b02a20"/>
  <text x="32" y="42" text-anchor="middle" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="25" font-weight="700" fill="#ffffff">RC</text>
</svg>
'''

CORE_LLMS_FULL = [
    "docs/index.md",
    "docs/quickstart.md",
    "docs/platforms.md",
    "docs/changelog.md",
    "docs/config.md",
    "docs/workspaces.md",
    "docs/server.md",
    "docs/agents.md",
    "docs/tools.md",
    "docs/skills.md",
    "docs/commands.md",
    "docs/persistent.md",
    "docs/permissions.md",
    "docs/providers.md",
    "docs/models.md",
    "docs/mcp-servers.md",
    "docs/plugins.md",
    "docs/websearch.md",
    "docs/cli/index.md",
    "docs/cli/config.md",
    "docs/cli/keybinds.md",
    "docs/cli/tui.md",
    "docs/cli/web.md",
    "docs/build/plugins/server.md",
    "docs/build/api.md",
    "docs/troubleshooting.md",
]

ALERT_LABELS = {
    "NOTE": ("Note", "note"),
    "TIP": ("Tip", "tip"),
    "IMPORTANT": ("Important", "important"),
    "WARNING": ("Warning", "warning"),
    "CAUTION": ("Caution", "caution"),
}

NAV_GROUPS: list[tuple[str, list[tuple[str, str]]]] = [
    ("Getting Started", [
        ("Introduction", "docs/index.md"),
        ("Quickstart", "docs/quickstart.md"),
        ("Platform Support", "docs/platforms.md"),
        ("Changelog", "docs/changelog.md"),
    ]),
    ("Core Concepts", [
        ("Configuration", "docs/config.md"),
        ("Workspaces", "docs/workspaces.md"),
        ("Server", "docs/server.md"),
        ("Agents & Modes", "docs/agents.md"),
        ("Tools", "docs/tools.md"),
        ("Skills", "docs/skills.md"),
        ("Slash Commands", "docs/commands.md"),
        ("Persistent Mode", "docs/persistent.md"),
        ("Permissions", "docs/permissions.md"),
    ]),
    ("Providers, CLI & Interfaces", [
        ("Providers & Gateway Discovery", "docs/providers.md"),
        ("Models & Prompt Adapters", "docs/models.md"),
        ("MCP Servers", "docs/mcp-servers.md"),
        ("Plugins", "docs/plugins.md"),
        ("CLI Overview", "docs/cli/index.md"),
        ("CLI Settings", "docs/cli/config.md"),
        ("Keybinds", "docs/cli/keybinds.md"),
        ("Terminal UI (TUI)", "docs/cli/tui.md"),
        ("Web UI", "docs/cli/web.md"),
    ]),
    ("Build & Extend", [
        ("Server Plugins", "docs/build/plugins/server.md"),
        ("HTTP API", "docs/build/api.md"),
    ]),
    ("Operations", [
        ("Web Search", "docs/websearch.md"),
        ("Troubleshooting", "docs/troubleshooting.md"),
    ]),
]


def slugify(text: str) -> str:
    clean = re.sub(r"`([^`]*)`", r"\1", text)
    clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", clean)
    clean = clean.lower()
    clean = re.sub(r"[^a-z0-9\s-]", "", clean)
    clean = re.sub(r"\s+", "-", clean).strip("-")
    return clean or "section"


def rel_to_url(rel: str) -> str:
    if rel == "docs/index.md":
        return "/"
    if rel == "CONTRIBUTING.md":
        return "/contributing/"
    if rel.startswith("docs/"):
        sub = rel[len("docs/"):]
    else:
        sub = rel
    if sub.endswith("/index.md"):
        return "/" + sub[:-len("/index.md")] + "/"
    if sub.endswith(".md"):
        return "/" + sub[:-3] + "/"
    return "/" + sub


def rel_to_out(rel: str) -> Path:
    url = rel_to_url(rel).strip("/")
    if not url:
        return OUT_DIR / "index.html"
    return OUT_DIR / url / "index.html"


def rewrite_href(href: str, current_rel: str) -> str:
    href = href.strip()
    if not href or href.startswith(("#", "mailto:", "tel:")):
        return href
    if href.startswith(RAW_PREFIX):
        target = href[len(RAW_PREFIX):]
        path_part, _, frag = target.partition("#")
        if path_part.endswith(".md") and (ROOT / path_part).exists():
            return rel_to_url(path_part) + (f"#{frag}" if frag else "")
        return href
    if href.startswith(("http://", "https://")):
        return href
    path_part, _, frag = href.partition("#")
    if path_part.endswith(".md"):
        base = (ROOT / current_rel).parent
        try:
            resolved = (base / path_part).resolve().relative_to(ROOT)
            return rel_to_url(resolved.as_posix()) + (f"#{frag}" if frag else "")
        except ValueError:
            pass
    return href


def parse_frontmatter(raw: str) -> tuple[dict[str, str], str]:
    meta: dict[str, str] = {}
    if not raw.startswith("---\n"):
        return meta, raw
    end = raw.find("\n---\n", 4)
    if end == -1:
        return meta, raw
    for line in raw[4:end].splitlines():
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            val = m.group(2).strip().strip('"').strip("'")
            meta[m.group(1)] = val
    return meta, raw[end + 5:]


def render_inline(text: str, current_rel: str) -> str:
    placeholders: list[str] = []

    def stash(fragment: str) -> str:
        idx = len(placeholders)
        placeholders.append(fragment)
        return f"\x00PH{idx}\x00"

    # Inline code first
    text = re.sub(
        r"`([^`]+)`",
        lambda m: stash(f"<code>{html.escape(m.group(1))}</code>"),
        text,
    )
    # Links [label](url)
    def repl_link(m: re.Match[str]) -> str:
        label = m.group(1)
        url = rewrite_href(m.group(2), current_rel)
        is_ext = url.startswith(("http://", "https://"))
        attrs = ' target="_blank" rel="noopener noreferrer"' if is_ext else ""
        rendered_label = html.escape(label)
        rendered_label = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", rendered_label)
        return stash(f'<a href="{html.escape(url, quote=True)}"{attrs}>{rendered_label}</a>')

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, text)
    # Escape remaining HTML
    text = html.escape(text)
    # Bold & italic
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", text)
    # Restore placeholders
    for i, frag in enumerate(placeholders):
        text = text.replace(f"\x00PH{i}\x00", frag)
    return text


def is_table_sep(line: str) -> bool:
    stripped = line.strip()
    if "|" not in stripped:
        return False
    cells = [c.strip() for c in stripped.strip("|").split("|")]
    return all(re.match(r"^:?-{2,}:?$", c) for c in cells if c != "") and len(cells) >= 1


def split_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [c.strip() for c in stripped.split("|")]


def render_markdown(body: str, current_rel: str) -> tuple[str, list[tuple[int, str, str]], str]:
    lines = body.splitlines()
    out: list[str] = []
    toc: list[tuple[int, str, str]] = []
    used_ids: dict[str, int] = {}
    plain_parts: list[str] = []

    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Fenced code block
        fm = re.match(r"^(`{3,})(.*)$", stripped)
        if fm:
            fence = fm.group(1)
            info = fm.group(2).strip()
            lang = info.split()[0] if info else ""
            title_m = re.search(r'title="([^"]+)"', info)
            code_lines: list[str] = []
            i += 1
            while i < n and not re.match(rf"^\s*{re.escape(fence)}\s*$", lines[i]):
                code_lines.append(lines[i])
                i += 1
            if i < n:
                i += 1
            code_html = html.escape("\n".join(code_lines))
            header_parts = []
            if title_m:
                header_parts.append(f'<span class="code-title">{html.escape(title_m.group(1))}</span>')
            elif lang:
                header_parts.append(f'<span class="code-lang">{html.escape(lang)}</span>')
            header_html = "".join(header_parts)
            cls = f' class="language-{html.escape(lang)}"' if lang else ""
            out.append(
                f'<div class="code-block">'
                f'<div class="code-head">{header_html}<button class="copy-btn" type="button" data-copy>Copy</button></div>'
                f'<pre><code{cls}>{code_html}</code></pre>'
                f'</div>'
            )
            continue

        # Horizontal rule
        if re.match(r"^(?:---+|\*\*\*+)$", stripped):
            out.append("<hr>")
            i += 1
            continue

        # Heading
        hm = re.match(r"^(#{1,6})\s+(.+?)\s*#*$", line)
        if hm:
            level = len(hm.group(1))
            text = hm.group(2).strip()
            base_id = slugify(text)
            count = used_ids.get(base_id, 0)
            used_ids[base_id] = count + 1
            hid = base_id if count == 0 else f"{base_id}-{count}"
            if level in (2, 3):
                toc.append((level, text, hid))
            out.append(
                f'<h{level} id="{hid}">{render_inline(text, current_rel)}'
                f' <a class="anchor" href="#{hid}" aria-label="Link to heading">#</a></h{level}>'
            )
            plain_parts.append(text)
            i += 1
            continue

        # Blockquote / GitHub Alert
        if stripped.startswith(">"):
            bq_lines: list[str] = []
            while i < n and lines[i].lstrip().startswith(">"):
                bq_lines.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            alert_m = re.match(r"^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*$", bq_lines[0].strip()) if bq_lines else None
            if alert_m:
                label, css = ALERT_LABELS[alert_m.group(1)]
                inner, _, _ = render_markdown("\n".join(bq_lines[1:]), current_rel)
                out.append(f'<div class="alert alert-{css}"><div class="alert-title">{label}</div>{inner}</div>')
            else:
                inner, _, _ = render_markdown("\n".join(bq_lines), current_rel)
                out.append(f"<blockquote>{inner}</blockquote>")
            continue

        # Table
        if "|" in line and i + 1 < n and is_table_sep(lines[i + 1]):
            headers = split_table_row(line)
            i += 2
            rows: list[list[str]] = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                rows.append(split_table_row(lines[i]))
                i += 1
            thead = "".join(f"<th>{render_inline(c, current_rel)}</th>" for c in headers)
            tbody_rows = []
            for r in rows:
                padded = r + [""] * max(0, len(headers) - len(r))
                cells = "".join(f"<td>{render_inline(c, current_rel)}</td>" for c in padded[:len(headers)])
                tbody_rows.append(f"<tr>{cells}</tr>")
            out.append(
                f'<div class="table-wrap"><table><thead><tr>{thead}</tr></thead>'
                f'<tbody>{"".join(tbody_rows)}</tbody></table></div>'
            )
            continue

        # Unordered list
        if re.match(r"^\s*[-*+]\s+", line):
            items: list[str] = []
            while i < n and (re.match(r"^\s*[-*+]\s+", lines[i]) or (lines[i].startswith("  ") and lines[i].strip() and not re.match(r"^\s*(`{3,}|#{1,6}\s)", lines[i]))):
                if re.match(r"^\s*[-*+]\s+", lines[i]):
                    items.append(re.sub(r"^\s*[-*+]\s+", "", lines[i]).strip())
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            li_html = "".join(f"<li>{render_inline(it, current_rel)}</li>" for it in items)
            out.append(f"<ul>{li_html}</ul>")
            plain_parts.extend(items)
            continue

        # Ordered list
        if re.match(r"^\s*\d+\.\s+", line):
            items = []
            while i < n and (re.match(r"^\s*\d+\.\s+", lines[i]) or (lines[i].startswith("   ") and lines[i].strip() and not re.match(r"^\s*(`{3,}|#{1,6}\s)", lines[i]))):
                if re.match(r"^\s*\d+\.\s+", lines[i]):
                    items.append(re.sub(r"^\s*\d+\.\s+", "", lines[i]).strip())
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            li_html = "".join(f"<li>{render_inline(it, current_rel)}</li>" for it in items)
            out.append(f"<ol>{li_html}</ol>")
            plain_parts.extend(items)
            continue

        # Paragraph
        para: list[str] = []
        while i < n:
            cur = lines[i]
            cs = cur.strip()
            if (
                not cs
                or cs.startswith(("```", ">", "#"))
                or re.match(r"^(?:---+|\*\*\*+)$", cs)
                or re.match(r"^\s*[-*+]\s+", cur)
                or re.match(r"^\s*\d+\.\s+", cur)
                or ("|" in cur and i + 1 < n and is_table_sep(lines[i + 1]))
            ):
                break
            para.append(cs)
            i += 1
        ptext = " ".join(para)
        out.append(f"<p>{render_inline(ptext, current_rel)}</p>")
        plain_parts.append(ptext)

    snippet = re.sub(r"\s+", " ", " ".join(plain_parts))[:180]
    return "\n".join(out), toc, snippet


STYLES = """
/* ============================================================
   RedCode Docs — design tokens
   ============================================================ */
:root {
  --font-sans: "Instrument Sans", ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
  --font-display: "Instrument Serif", ui-serif, Georgia, "Times New Roman", serif;
  --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;

  --bg: #fbfaf8;
  --surface: #ffffff;
  --surface-2: #f4f2ed;
  --surface-3: #ebe7df;
  --text: #191813;
  --text-2: #48443c;
  --muted: #7b756b;
  --border: #e6e1d7;
  --border-strong: #d3ccbf;

  --accent: #b02a20;
  --accent-hover: #8c1f17;
  --accent-tint: #fbeeec;
  --accent-tint-2: #f4d9d5;

  --warn: #8d5a0c;
  --warn-tint: #fbf3e4;
  --warn-border: #eee0c2;
  --danger: #98321f;
  --danger-tint: #fbeeea;
  --danger-border: #f0d5cd;
  --note: #1f5fa8;
  --note-tint: #eef3fb;
  --note-border: #d8e4f4;
  --tip: #0f6b45;
  --tip-tint: #ebf6f0;
  --tip-border: #cfe8db;

  --shadow-xs: 0 1px 1px rgba(25, 24, 19, .04);
  --shadow-sm: 0 1px 2px rgba(25, 24, 19, .05), 0 1px 1px rgba(25, 24, 19, .03);
  --shadow-md: 0 10px 30px -18px rgba(25, 24, 19, .35), 0 2px 6px -3px rgba(25, 24, 19, .07);
  --shadow-lg: 0 30px 70px -30px rgba(25, 24, 19, .38), 0 2px 10px -4px rgba(25, 24, 19, .08);

  --ease: cubic-bezier(.22, .68, .32, 1);
  --ease-spring: cubic-bezier(.16, 1.02, .28, 1);
  --dur: .24s;

  --topbar-h: 60px;
  --sidebar-w: 272px;
  --r-sm: 6px;
  --radius: 10px;
  --r-lg: 14px;
}

[data-theme="dark"] {
  --bg: #0d0f0e;
  --surface: #141715;
  --surface-2: #1a1e1b;
  --surface-3: #232824;
  --text: #ecebe4;
  --text-2: #c3bfb6;
  --muted: #948f85;
  --border: #242825;
  --border-strong: #343936;

  --accent: #f08170;
  --accent-hover: #ff9d8c;
  --accent-tint: #2a1512;
  --accent-tint-2: #3a1c17;

  --warn: #dcae63;
  --warn-tint: #221c11;
  --warn-border: #3a301c;
  --danger: #dd8b77;
  --danger-tint: #241511;
  --danger-border: #3a241d;
  --note: #8bb8ee;
  --note-tint: #131c28;
  --note-border: #1f2d3d;
  --tip: #6fd0a2;
  --tip-tint: #11241b;
  --tip-border: #1d382a;

  --shadow-xs: 0 1px 1px rgba(0, 0, 0, .5);
  --shadow-sm: 0 1px 2px rgba(0, 0, 0, .45);
  --shadow-md: 0 10px 30px -18px rgba(0, 0, 0, .9), 0 2px 6px -3px rgba(0, 0, 0, .5);
  --shadow-lg: 0 30px 70px -30px rgba(0, 0, 0, 1), 0 2px 10px -4px rgba(0, 0, 0, .6);
}

*, *::before, *::after { box-sizing: border-box; }

html {
  -webkit-text-size-adjust: 100%;
  scroll-behavior: smooth;
  scroll-padding-top: calc(var(--topbar-h) + 28px);
}

body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: var(--font-sans);
  font-size: 15.5px;
  line-height: 1.68;
  letter-spacing: -0.003em;
  font-feature-settings: "ss01", "cv01";
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  text-rendering: optimizeLegibility;
}

body::after {
  content: "";
  position: fixed;
  inset: 0;
  z-index: 9999;
  pointer-events: none;
  opacity: .028;
  background-image: url("data:image/svg+xml;charset=utf-8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' height='140'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.82' numOctaves='3'/%3E%3C/filter%3E%3Crect width='140' height='140' filter='url(%23n)'/%3E%3C/svg%3E");
}
[data-theme="dark"] body::after { opacity: .045; }

html.theme-anim,
html.theme-anim body,
html.theme-anim .topbar,
html.theme-anim .sidebar,
html.theme-anim .code-block,
html.theme-anim .alert,
html.theme-anim .table-wrap,
html.theme-anim .search-panel {
  transition: background-color .34s var(--ease), color .34s var(--ease),
              border-color .34s var(--ease), box-shadow .34s var(--ease) !important;
}

::selection { background: var(--accent-tint-2); color: var(--text); }

* { scrollbar-width: thin; scrollbar-color: var(--border-strong) transparent; }
::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-thumb { background: var(--border-strong); border-radius: 10px; border: 3px solid var(--bg); }
::-webkit-scrollbar-track { background: transparent; }

a { color: inherit; text-decoration: none; }
button { font: inherit; color: inherit; background: none; border: 0; cursor: pointer; }
input { font: inherit; }
img { max-width: 100%; height: auto; }

:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; border-radius: var(--r-sm); }

.skip {
  position: absolute; left: 12px; top: -60px;
  background: var(--surface); color: var(--text);
  border: 1px solid var(--border-strong);
  padding: 8px 14px; border-radius: var(--r-sm); z-index: 200;
  transition: top .2s var(--ease);
}
.skip:focus { top: 12px; }

kbd {
  font-family: var(--font-mono);
  font-size: 10.5px;
  line-height: 1;
  padding: 3px 5px;
  border-radius: 5px;
  border: 1px solid var(--border);
  border-bottom: 1.5px solid var(--border-strong);
  background: var(--surface-2);
  color: var(--muted);
}

/* ============================================================
   TOP BAR
   ============================================================ */
.topbar {
  position: sticky; top: 0; z-index: 60;
  height: var(--topbar-h);
  background: color-mix(in srgb, var(--bg) 84%, transparent);
  backdrop-filter: saturate(1.5) blur(14px);
  -webkit-backdrop-filter: saturate(1.5) blur(14px);
  border-bottom: 1px solid var(--border);
}
.topbar-inner {
  height: 100%;
  display: flex; align-items: center; gap: 8px;
  padding: 0 22px;
  max-width: 1600px; margin: 0 auto;
}

.progress { position: absolute; left: 0; right: 0; bottom: -1px; height: 2px; pointer-events: none; }
.progress span {
  display: block; height: 100%; width: 0;
  background: var(--accent);
  opacity: .55;
  border-radius: 0 2px 2px 0;
  transition: width .12s linear;
}

.brand {
  display: inline-flex; align-items: center; gap: 9px;
  padding: 5px 9px 5px 5px; border-radius: 8px;
  flex-shrink: 0;
  transition: background var(--dur) var(--ease);
}
.brand:hover { background: var(--surface-2); }
.brand-mark {
  width: 26px; height: 26px; border-radius: 8px;
  background: var(--accent);
  display: grid; place-items: center;
  flex-shrink: 0;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, .18), var(--shadow-xs);
}
.brand-rc {
  font-family: var(--font-mono);
  font-size: 9.5px; font-weight: 500; letter-spacing: .04em;
  color: #fff; line-height: 1;
}
[data-theme="dark"] .brand-rc { color: #1a0d0a; }
.brand-name { font-weight: 600; font-size: 15px; letter-spacing: -0.018em; }
.brand-badge {
  font-family: var(--font-mono);
  font-size: 10px; color: var(--muted);
  border: 1px solid var(--border);
  padding: 2px 6px; border-radius: 20px;
  background: var(--surface);
  letter-spacing: .02em;
}

.topbar-sep { width: 1px; height: 18px; background: var(--border); margin: 0 8px; }

.topnav { display: flex; align-items: center; gap: 1px; }
.topnav a {
  font-size: 13.5px; color: var(--muted); font-weight: 500;
  padding: 6px 10px; border-radius: 7px;
  transition: color var(--dur) var(--ease), background var(--dur) var(--ease);
}
.topnav a:hover { color: var(--text); background: var(--surface-2); }

.topbar-spacer { flex: 1; }

.search-trigger {
  display: inline-flex; align-items: center; gap: 9px;
  height: 34px; padding: 0 9px 0 11px;
  min-width: 216px;
  border: 1px solid var(--border);
  border-radius: 9px;
  background: var(--surface);
  color: var(--muted);
  font-size: 13.5px;
  box-shadow: var(--shadow-xs);
  transition: border-color var(--dur) var(--ease), color var(--dur) var(--ease),
              box-shadow var(--dur) var(--ease), background var(--dur) var(--ease);
}
.search-trigger:hover { border-color: var(--border-strong); color: var(--text-2); box-shadow: var(--shadow-sm); }
.search-trigger .keys { margin-left: auto; display: flex; gap: 3px; }

.topbar-actions { display: flex; align-items: center; gap: 2px; }

.icon-btn {
  width: 34px; height: 34px; border-radius: 8px;
  display: grid; place-items: center;
  color: var(--muted);
  transition: background var(--dur) var(--ease), color var(--dur) var(--ease), transform var(--dur) var(--ease);
}
.icon-btn:hover { background: var(--surface-2); color: var(--text); }
.icon-btn:active { transform: scale(.94); }
.menu-btn { display: none; }

[data-theme="light"] .icon-moon { display: block; }
[data-theme="light"] .icon-sun { display: none; }
[data-theme="dark"] .icon-moon { display: none; }
[data-theme="dark"] .icon-sun { display: block; }

/* ============================================================
   SHELL
   ============================================================ */
.shell {
  display: grid;
  grid-template-columns: var(--sidebar-w) minmax(0, 1fr);
  max-width: 1600px;
  margin: 0 auto;
}

.sidebar {
  position: sticky; top: var(--topbar-h);
  height: calc(100vh - var(--topbar-h));
  overflow-y: auto;
  overscroll-behavior: contain;
  padding: 30px 16px 44px 20px;
  border-right: 1px solid var(--border);
}

.nav-group + .nav-group { margin-top: 28px; }
.nav-group-title {
  font-size: 10.5px; font-weight: 600;
  text-transform: uppercase; letter-spacing: .1em;
  color: var(--muted);
  padding: 0 10px; margin-bottom: 8px;
  opacity: .85;
}
.nav-link {
  position: relative;
  display: flex; align-items: center; gap: 8px;
  padding: 6.5px 10px;
  border-radius: 7px;
  font-size: 14px; font-weight: 450;
  color: var(--text-2);
  line-height: 1.4;
  transition: background var(--dur) var(--ease), color var(--dur) var(--ease);
}
.nav-link::before {
  content: "";
  position: absolute;
  left: -13px; top: 50%;
  width: 2px; height: 14px;
  border-radius: 2px;
  background: var(--accent);
  transform: translateY(-50%) scaleY(0);
  opacity: 0;
  transition: transform .32s var(--ease-spring), opacity .24s var(--ease);
}
.nav-link:hover { background: var(--surface-2); color: var(--text); }
.nav-link.active { background: var(--accent-tint); color: var(--accent); font-weight: 550; }
.nav-link.active::before { transform: translateY(-50%) scaleY(1); opacity: 1; }

.sidebar-foot {
  margin-top: 32px; padding: 16px 10px 0;
  border-top: 1px solid var(--border);
  font-size: 12.5px; color: var(--muted);
  display: flex; flex-direction: column; gap: 7px;
}
.sidebar-foot a { color: var(--text-2); transition: color var(--dur) var(--ease); }
.sidebar-foot a:hover { color: var(--accent); }

.backdrop {
  display: none;
  position: fixed; inset: var(--topbar-h) 0 0 0;
  background: rgba(13, 15, 14, .4);
  backdrop-filter: blur(2px);
  z-index: 45;
  opacity: 0;
  transition: opacity .26s var(--ease);
}

.main { min-width: 0; }

.main-inner {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 208px;
  gap: 60px;
  max-width: 1140px;
  padding: 44px 40px 88px 50px;
}

.page { display: block; animation: pageIn .34s var(--ease) both; }
@keyframes pageIn { from { opacity: 0; transform: translateY(7px); } to { opacity: 1; transform: none; } }

.breadcrumb {
  display: flex; align-items: center; gap: 7px;
  font-size: 12px; color: var(--muted);
  margin-bottom: 18px;
}
.breadcrumb a { transition: color var(--dur) var(--ease); }
.breadcrumb a:hover { color: var(--text); }
.breadcrumb span { opacity: .55; }

/* ============================================================
   PROSE
   ============================================================ */
.prose { max-width: 700px; }
.prose h1 {
  font-family: var(--font-display);
  font-weight: 400;
  font-size: 2.62rem; line-height: 1.1;
  letter-spacing: -0.008em;
  margin: 0 0 16px;
}
.prose h2 {
  position: relative;
  font-size: 1.2rem; line-height: 1.35;
  letter-spacing: -0.014em; font-weight: 620;
  margin: 52px 0 12px;
  scroll-margin-top: calc(var(--topbar-h) + 28px);
}
.prose h3 {
  font-size: 1rem; font-weight: 620;
  letter-spacing: -0.01em;
  margin: 32px 0 8px;
  scroll-margin-top: calc(var(--topbar-h) + 28px);
}
.prose h2 + h3 { margin-top: 18px; }
.prose p { margin: 0 0 17px; color: var(--text-2); }
.page-desc {
  font-size: 1.04rem; line-height: 1.66; color: var(--muted);
  margin: 0 0 30px; max-width: 610px;
}
.prose strong { color: var(--text); font-weight: 620; }
.prose ul, .prose ol { margin: 0 0 18px; padding-left: 20px; color: var(--text-2); }
.prose li { margin: 6px 0; }
.prose li::marker { color: var(--border-strong); }
.prose hr { border: 0; border-top: 1px solid var(--border); margin: 40px 0; }

a.anchor {
  display: inline-block;
  margin-left: 8px;
  font-family: var(--font-mono);
  font-size: .62em;
  font-weight: 400;
  color: var(--muted);
  opacity: 0;
  transform: translateX(-3px);
  transition: opacity .18s var(--ease), transform .18s var(--ease), color .18s var(--ease);
  vertical-align: middle;
  text-decoration: none !important;
}
.prose h2:hover a.anchor, .prose h3:hover a.anchor, a.anchor:focus-visible { opacity: 1; transform: none; }
a.anchor:hover { color: var(--accent); }

.prose a:not(.anchor) {
  color: var(--accent);
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 3px;
  text-decoration-color: color-mix(in srgb, var(--accent) 34%, transparent);
  transition: text-decoration-color var(--dur) var(--ease);
}
.prose a:not(.anchor):hover { text-decoration-color: var(--accent); }

.prose code {
  font-family: var(--font-mono);
  font-size: .835em;
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: 5px;
  padding: 1.5px 5px;
  color: var(--text);
  white-space: nowrap;
  letter-spacing: -0.01em;
}

/* ---------- code block ---------- */
.code-block {
  margin: 0 0 22px;
  border: 1px solid var(--border);
  border-radius: var(--r-lg);
  background: var(--surface);
  overflow: hidden;
  box-shadow: var(--shadow-xs);
  transition: border-color var(--dur) var(--ease), box-shadow var(--dur) var(--ease);
}
.code-block:hover { border-color: var(--border-strong); box-shadow: var(--shadow-sm); }
.code-head {
  display: flex; align-items: center; gap: 8px;
  padding: 8px 8px 8px 14px;
  border-bottom: 1px solid var(--border);
  background: var(--surface-2);
  font-family: var(--font-mono);
  font-size: 11px; color: var(--muted);
  letter-spacing: .01em;
  min-height: 38px;
}
.code-lang, .code-title { text-transform: none; }
.code-head .code-lang { text-transform: uppercase; letter-spacing: .1em; font-size: 9.5px; opacity: .8; }
.code-head .copy-btn { margin-left: auto; }
.copy-btn {
  display: inline-flex; align-items: center; gap: 5px;
  font-family: var(--font-sans);
  font-size: 11.5px; font-weight: 500;
  color: var(--muted);
  padding: 3px 8px; border-radius: 6px;
  border: 1px solid transparent;
  transition: background var(--dur) var(--ease), color var(--dur) var(--ease),
              border-color var(--dur) var(--ease), transform .12s var(--ease);
}
.copy-btn:hover { background: var(--surface); border-color: var(--border); color: var(--text); }
.copy-btn:active { transform: scale(.95); }
.copy-btn.is-done { color: var(--accent); border-color: var(--accent-tint-2); background: var(--accent-tint); }
.code-block pre {
  margin: 0; padding: 16px 18px;
  overflow-x: auto;
  font-family: var(--font-mono);
  font-size: 12.6px; line-height: 1.75;
  color: var(--text);
  tab-size: 2;
}
.code-block pre code {
  background: none; border: 0; padding: 0;
  font-size: inherit; white-space: pre; color: inherit;
}

/* ---------- alerts ---------- */
.alert {
  display: block;
  padding: 14px 16px;
  border-radius: 12px;
  border: 1px solid var(--note-border);
  border-left-width: 2px;
  border-left-color: var(--note);
  background: var(--note-tint);
  margin: 0 0 22px;
  font-size: 14.5px;
  line-height: 1.62;
}
.alert p { margin: 0 0 8px; color: var(--text-2); }
.alert p:last-child { margin-bottom: 0; }
.alert-title {
  display: block;
  font-weight: 620; color: var(--note);
  margin-bottom: 3px; font-size: 13px;
  letter-spacing: .01em;
}
.alert-tip { border-color: var(--tip-border); border-left-color: var(--tip); background: var(--tip-tint); }
.alert-tip .alert-title { color: var(--tip); }
.alert-important { border-color: var(--accent-tint-2); border-left-color: var(--accent); background: var(--accent-tint); }
.alert-important .alert-title { color: var(--accent); }
.alert-warning { border-color: var(--warn-border); border-left-color: var(--warn); background: var(--warn-tint); }
.alert-warning .alert-title { color: var(--warn); }
.alert-caution { border-color: var(--danger-border); border-left-color: var(--danger); background: var(--danger-tint); }
.alert-caution .alert-title { color: var(--danger); }
blockquote {
  margin: 0 0 20px; padding: 2px 0 2px 16px;
  border-left: 2px solid var(--border-strong);
  color: var(--muted); font-style: italic;
}

/* ---------- tables ---------- */
.table-wrap {
  margin: 0 0 24px;
  border: 1px solid var(--border);
  border-radius: var(--r-lg);
  overflow: hidden auto;
  background: var(--surface);
  box-shadow: var(--shadow-xs);
}
.table-wrap table { width: 100%; border-collapse: collapse; font-size: 13.8px; }
.table-wrap thead th {
  text-align: left;
  font-size: 10.5px; font-weight: 600; letter-spacing: .09em;
  text-transform: uppercase; color: var(--muted);
  padding: 10px 15px;
  background: var(--surface-2);
  border-bottom: 1px solid var(--border);
  white-space: nowrap;
}
.table-wrap tbody td {
  padding: 11px 15px;
  border-bottom: 1px solid var(--border);
  color: var(--text-2);
  vertical-align: top;
}
.table-wrap tbody tr:last-child td { border-bottom: 0; }
.table-wrap tbody tr { transition: background var(--dur) var(--ease); }
.table-wrap tbody tr:hover td { background: color-mix(in srgb, var(--surface-2) 70%, transparent); }
.table-wrap tbody td:first-child { color: var(--text); }
.table-wrap td code { white-space: nowrap; }

/* ---------- TOC ---------- */
.toc {
  position: sticky;
  top: calc(var(--topbar-h) + 44px);
  align-self: start;
  font-size: 12.8px;
  max-height: calc(100vh - var(--topbar-h) - 88px);
  overflow-y: auto;
}
.toc-title {
  font-size: 10.5px; font-weight: 600; text-transform: uppercase;
  letter-spacing: .1em; color: var(--muted);
  margin-bottom: 12px;
  opacity: .85;
}
.toc a {
  display: block;
  padding: 4.5px 0 4.5px 12px;
  border-left: 1px solid var(--border);
  color: var(--muted);
  line-height: 1.45;
  transition: color var(--dur) var(--ease), border-color var(--dur) var(--ease), padding-left var(--dur) var(--ease);
}
.toc a:hover { color: var(--text); }
.toc a.is-active { color: var(--accent); border-left-color: var(--accent); font-weight: 500; padding-left: 14px; }
.toc a.lvl-3 { padding-left: 24px; font-size: 12.3px; }
.toc a.lvl-3.is-active { padding-left: 26px; }

/* ---------- page footer ---------- */
.page-footer {
  max-width: 700px;
  margin-top: 56px;
  padding-top: 24px;
  border-top: 1px solid var(--border);
  display: flex; align-items: center; justify-content: space-between;
  flex-wrap: wrap; gap: 14px;
  font-size: 12.5px; color: var(--muted);
}
.page-footer a { color: var(--text-2); transition: color var(--dur) var(--ease); }
.page-footer a:hover { color: var(--accent); }
.page-footer .stamp { font-family: var(--font-mono); font-size: 10.5px; opacity: .75; }

/* ============================================================
   SEARCH MODAL
   ============================================================ */
.search-modal[hidden] { display: none; }
.search-modal {
  position: fixed; inset: 0; z-index: 120;
  display: grid; place-items: start center;
  padding: 12vh 16px 16px;
}
.search-backdrop {
  position: absolute; inset: 0;
  background: rgba(13, 15, 14, .45);
  backdrop-filter: blur(4px);
  animation: fadeIn .2s var(--ease) both;
}
@keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }
.search-panel {
  position: relative;
  width: 100%; max-width: 552px;
  background: var(--surface);
  border: 1px solid var(--border-strong);
  border-radius: 16px;
  box-shadow: var(--shadow-lg);
  overflow: hidden;
  animation: popIn .3s var(--ease-spring) both;
}
@keyframes popIn { from { opacity: 0; transform: translateY(-10px) scale(.985); } to { opacity: 1; transform: none; } }

.search-input-row {
  display: flex; align-items: center; gap: 10px;
  padding: 14px 16px;
  border-bottom: 1px solid var(--border);
  color: var(--muted);
}
.search-input-row input {
  flex: 1; border: 0; outline: none; background: none;
  color: var(--text); font-size: 15px;
  letter-spacing: -0.005em;
}
.search-input-row input::placeholder { color: var(--muted); }

.search-results { max-height: 52vh; overflow-y: auto; padding: 8px; }
.search-empty { padding: 28px 14px; text-align: center; color: var(--muted); font-size: 13.5px; }
.sr-group {
  font-size: 10px; font-weight: 600; letter-spacing: .1em; text-transform: uppercase;
  color: var(--muted); padding: 12px 10px 5px;
  opacity: .9;
}
.sr-item {
  display: flex; align-items: center; gap: 10px;
  padding: 9px 10px; border-radius: 8px;
  cursor: pointer; font-size: 14px;
  transition: background .12s var(--ease), color .12s var(--ease);
}
.sr-item svg { opacity: .5; flex-shrink: 0; }
.sr-item .path { margin-left: auto; font-size: 11px; color: var(--muted); font-family: var(--font-mono); }
.sr-item.is-sel { background: var(--accent-tint); color: var(--accent); }
.sr-item.is-sel svg { opacity: .9; }
.sr-item.is-sel .path { color: var(--accent); opacity: .75; }
.sr-item mark { background: transparent; color: inherit; font-weight: 650; }

.search-foot {
  display: flex; gap: 16px; align-items: center;
  padding: 10px 15px;
  border-top: 1px solid var(--border);
  background: var(--surface-2);
  font-size: 11.5px; color: var(--muted);
}
.search-foot span { display: inline-flex; align-items: center; gap: 4px; }

/* ============================================================
   RESPONSIVE
   ============================================================ */
@media (max-width: 1180px) {
  .main-inner { grid-template-columns: minmax(0, 1fr); padding-right: 34px; }
  .toc { display: none; }
}

@media (max-width: 900px) {
  :root { --sidebar-w: 286px; }
  .menu-btn { display: grid; }
  .topnav, .topbar-sep, .search-trigger .label, .search-trigger .keys { display: none; }
  .search-trigger {
    min-width: 0; width: 34px; padding: 0; justify-content: center;
    border-color: transparent; background: none; box-shadow: none;
  }
  .search-trigger:hover { background: var(--surface-2); box-shadow: none; }

  .shell { grid-template-columns: minmax(0, 1fr); }
  .sidebar {
    position: fixed;
    top: var(--topbar-h); left: 0; bottom: 0;
    width: var(--sidebar-w);
    background: var(--bg);
    z-index: 50;
    transform: translateX(-100%);
    transition: transform .3s var(--ease);
    box-shadow: var(--shadow-lg);
  }
  body.nav-open .sidebar { transform: none; }
  body.nav-open .backdrop { display: block; opacity: 1; }
  body.nav-open { overflow: hidden; }

  .main-inner { padding: 28px 20px 68px; }
  .prose h1 { font-size: 2.05rem; }
  .prose h2 { font-size: 1.14rem; margin-top: 40px; }
  .page-desc { font-size: .99rem; }
  .code-block pre { font-size: 12.1px; }
  .search-modal { padding-top: 8vh; }
  .search-panel { border-radius: 14px; }
}

@media (max-width: 480px) {
  .brand-badge { display: none; }
  .main-inner { padding: 22px 16px 60px; }
  .prose h1 { font-size: 1.85rem; }
  .alert { padding: 12px 13px; }
}

@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  *, *::before, *::after {
    animation-duration: .001ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: .001ms !important;
  }
}

@media print {
  .topbar, .sidebar, .toc, .page-footer, .backdrop, .progress, body::after { display: none !important; }
  .main-inner { grid-template-columns: 1fr; padding: 0; }
}
"""

SCRIPT = """
(function () {
  "use strict";

  var root = document.documentElement;
  var body = document.body;

  /* ---------------- theme ---------------- */
  var themeBtn = document.getElementById("theme-toggle");
  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.classList.add("theme-anim");
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("theme", next); } catch (e) {}
      window.setTimeout(function () { root.classList.remove("theme-anim"); }, 380);
    });
  }

  /* ---------------- mobile navigation ---------------- */
  var menuBtn = document.getElementById("menu-toggle");
  var backdrop = document.getElementById("backdrop");
  function closeNav() {
    body.classList.remove("nav-open");
    if (menuBtn) menuBtn.setAttribute("aria-expanded", "false");
  }
  if (menuBtn) {
    menuBtn.addEventListener("click", function () {
      var open = body.classList.toggle("nav-open");
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }
  if (backdrop) backdrop.addEventListener("click", closeNav);

  /* ---------------- reading progress ---------------- */
  var progressBar = document.getElementById("progress-bar");
  function updateProgress() {
    if (!progressBar) return;
    var h = document.documentElement;
    var max = h.scrollHeight - h.clientHeight;
    var pct = max > 0 ? (h.scrollTop / max) * 100 : 0;
    progressBar.style.width = Math.min(100, Math.max(0, pct)) + "%";
  }

  /* ---------------- table of contents scrollspy ---------------- */
  var tocLinks = Array.prototype.slice.call(document.querySelectorAll(".toc a"));
  var headings = tocLinks
    .map(function (a) { return document.getElementById(decodeURIComponent(a.hash.slice(1))); })
    .filter(Boolean);

  function setActiveToc() {
    if (!headings.length) return;
    var active = headings[0].id;
    headings.forEach(function (h) {
      if (h.getBoundingClientRect().top <= 130) active = h.id;
    });
    tocLinks.forEach(function (a) {
      a.classList.toggle("is-active", decodeURIComponent(a.hash.slice(1)) === active);
    });
  }

  var ticking = false;
  window.addEventListener("scroll", function () {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () {
      updateProgress();
      setActiveToc();
      ticking = false;
    });
  }, { passive: true });

  /* ---------------- copy buttons ---------------- */
  document.addEventListener("click", function (e) {
    var btn = e.target.closest("[data-copy]");
    if (!btn) return;
    var block = btn.closest(".code-block");
    var code = block ? block.querySelector("code") : null;
    if (!code) return;
    var text = code.innerText;
    var done = function () {
      btn.classList.add("is-done");
      btn.textContent = "Copied";
      setTimeout(function () { btn.classList.remove("is-done"); btn.textContent = "Copy"; }, 1600);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { fallback(text, done); });
    } else {
      fallback(text, done);
    }
  });

  function fallback(text, done) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand("copy"); done(); } catch (err) {}
    document.body.removeChild(ta);
  }

  /* ---------------- search ---------------- */
  var modal = document.getElementById("search-modal");
  var input = document.getElementById("search-input");
  var results = document.getElementById("search-results");
  var openBtn = document.getElementById("search-open");
  var index = null;
  var loading = false;
  var selected = 0;

  function loadIndex() {
    if (index || loading) return Promise.resolve(index || []);
    loading = true;
    return fetch("/search-index.json")
      .then(function (r) { return r.json(); })
      .then(function (data) { index = data; loading = false; return index; })
      .catch(function () { loading = false; index = []; return index; });
  }

  function openSearch() {
    if (!modal) return;
    modal.hidden = false;
    body.style.overflow = "hidden";
    input.value = "";
    selected = 0;
    renderResults("");
    loadIndex().then(function () { renderResults(input.value); });
    setTimeout(function () { input.focus(); }, 20);
  }
  function closeSearch() {
    if (!modal) return;
    modal.hidden = true;
    body.style.overflow = "";
  }

  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function highlight(text, q) {
    if (!q) return escapeHtml(text);
    var i = text.toLowerCase().indexOf(q);
    if (i < 0) return escapeHtml(text);
    return escapeHtml(text.slice(0, i)) + "<mark>" + escapeHtml(text.slice(i, i + q.length)) + "</mark>" + escapeHtml(text.slice(i + q.length));
  }

  function renderResults(q) {
    if (!results) return;
    var query = (q || "").trim().toLowerCase();
    var items = index || [];
    var list = query
      ? items.filter(function (i) {
          return (i.t + " " + (i.d || "") + " " + (i.g || "")).toLowerCase().indexOf(query) > -1;
        })
      : items.slice(0, 8);

    results.innerHTML = "";
    if (!list.length) {
      results.innerHTML = '<div class="search-empty">' +
        (index ? "No results for &ldquo;" + escapeHtml(q) + "&rdquo;" : "Loading index&hellip;") + "</div>";
      results._items = [];
      return;
    }

    var lastGroup = null;
    list.slice(0, 14).forEach(function (item, i) {
      if (item.g !== lastGroup) {
        var g = document.createElement("div");
        g.className = "sr-group";
        g.textContent = item.g || "Docs";
        results.appendChild(g);
        lastGroup = item.g;
      }
      var el = document.createElement("div");
      el.className = "sr-item" + (i === selected ? " is-sel" : "");
      el.dataset.i = i;
      el.innerHTML = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 6h10M4 12h16M4 18h7"/></svg>' +
        "<span>" + highlight(item.t, query) + "</span>" +
        '<span class="path">' + escapeHtml(item.u) + "</span>";
      el.addEventListener("click", function () { window.location.href = item.u; });
      results.appendChild(el);
    });
    results._items = list.slice(0, 14);
  }

  if (openBtn) openBtn.addEventListener("click", openSearch);
  if (modal) {
    modal.addEventListener("click", function (e) {
      if (e.target.hasAttribute("data-close-search")) closeSearch();
    });
  }
  if (input) {
    input.addEventListener("input", function () { selected = 0; renderResults(input.value); });
    input.addEventListener("keydown", function (e) {
      var items = results._items || [];
      if (e.key === "ArrowDown") {
        e.preventDefault();
        selected = Math.min(selected + 1, items.length - 1);
        updateSel();
      } else if (e.key === "ArrowUp") {
        e.preventDefault();
        selected = Math.max(selected - 1, 0);
        updateSel();
      } else if (e.key === "Enter") {
        e.preventDefault();
        if (items[selected]) window.location.href = items[selected].u;
      } else if (e.key === "Escape") {
        closeSearch();
      }
    });
  }

  function updateSel() {
    results.querySelectorAll(".sr-item").forEach(function (el) {
      var on = Number(el.dataset.i) === selected;
      el.classList.toggle("is-sel", on);
      if (on && el.scrollIntoView) el.scrollIntoView({ block: "nearest" });
    });
  }

  document.addEventListener("keydown", function (e) {
    var tag = (e.target.tagName || "").toLowerCase();
    var typing = tag === "input" || tag === "textarea";
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
      e.preventDefault();
      if (!modal) return;
      modal.hidden ? openSearch() : closeSearch();
    } else if (e.key === "/" && !typing && modal && modal.hidden) {
      e.preventDefault();
      openSearch();
    } else if (e.key === "Escape" && modal && !modal.hidden) {
      closeSearch();
    }
  });

  /* ---------------- init ---------------- */
  updateProgress();
  setActiveToc();
  loadIndex();
})();
"""


def build() -> None:
    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir(parents=True)

    (OUT_DIR / "styles.css").write_text(STYLES.strip() + "\n", encoding="utf-8")
    (OUT_DIR / "app.js").write_text(SCRIPT.strip() + "\n", encoding="utf-8")

    # Copy raw Markdown + llms.txt + JSON schemas for direct agent & editor consumption
    shutil.copy2(DOCS_DIR / "llms.txt", OUT_DIR / "llms.txt")
    shutil.copytree(DOCS_DIR, OUT_DIR / "docs")
    if (ROOT / "schema").exists():
        shutil.copytree(ROOT / "schema", OUT_DIR / "schema")
    if (ROOT / "static").exists():
        shutil.copytree(ROOT / "static", OUT_DIR, dirs_exist_ok=True)

    # Collect known pages in nav order + any ungrouped fallback
    nav_lookup: dict[str, tuple[str, str]] = {}
    ordered: list[tuple[str, str, str]] = []
    for group, entries in NAV_GROUPS:
        for label, rel in entries:
            if (ROOT / rel).exists():
                nav_lookup[rel] = (group, label)
                ordered.append((group, label, rel))

    search_index: list[dict[str, str]] = []

    def render_sidebar(active_rel: str) -> str:
        parts = []
        for group, entries in NAV_GROUPS:
            links = []
            for label, rel in entries:
                if not (ROOT / rel).exists():
                    continue
                cls = "nav-link active" if rel == active_rel else "nav-link"
                links.append(f'<a class="{cls}" href="{rel_to_url(rel)}">{html.escape(label)}</a>')
            if links:
                parts.append(
                    f'<div class="nav-group"><div class="nav-group-title">{html.escape(group)}</div>'
                    f'{"".join(links)}</div>'
                )
        return "".join(parts)

    THEME_INIT = (
        "<script>(function(){try{var t=localStorage.getItem('theme');"
        "if(!t){t=window.matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';}"
        "document.documentElement.setAttribute('data-theme',t);}catch(e){}})();</script>"
    )

    for group, label, rel in ordered:
        src = ROOT / rel
        raw = src.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(raw)
        title = meta.get("title") or label
        desc = meta.get("description", "")
        html_body, toc, snippet = render_markdown(body, rel)
        url = rel_to_url(rel)
        search_index.append({
            "t": title,
            "g": group,
            "u": url,
            "d": desc or snippet,
        })

        has_h1 = bool(re.search(r"<h1[\s>]", html_body))
        head_html = "" if has_h1 else f"<h1>{html.escape(title)}</h1>"
        desc_html = f'<p class="page-desc">{html.escape(desc)}</p>' if desc and not has_h1 else ""
        toc_html = "".join(
            f'<a class="lvl-{lvl}" href="#{hid}">{html.escape(re.sub(r"`([^`]*)`", r"\\1", text))}</a>'
            for lvl, text, hid in toc
        )
        toc_block = f'<aside class="toc"><div class="toc-title">On this page</div>{toc_html}</aside>' if toc else '<aside class="toc"></aside>'
        edit_url = f"https://github.com/red-code-cli/redcode-docs/blob/main/{rel}"

        canonical = f"{SITE_URL}{url}"
        meta_desc = (desc or snippet).strip()
        gsc_meta = (
            f'\n  <meta name="google-site-verification" content="{html.escape(GSC_VERIFICATION, quote=True)}">'
            if GSC_VERIFICATION
            else ""
        )
        if url == "/":
            ld_data = {
                "@context": "https://schema.org",
                "@graph": [
                    {
                        "@type": "WebSite",
                        "name": "RedCode Docs",
                        "url": f"{SITE_URL}/",
                        "description": "Official documentation for RedCode CLI on Linux ARM64 (glibc and musl).",
                        "inLanguage": "en",
                    },
                    {
                        "@type": "SoftwareApplication",
                        "name": "RedCode CLI",
                        "applicationCategory": "DeveloperApplication",
                        "operatingSystem": "Linux ARM64 (glibc, musl)",
                        "softwareVersion": REDCODE_VERSION,
                        "url": f"{SITE_URL}/",
                        "downloadUrl": f"{REPO_URL}/releases/latest",
                        "codeRepository": REPO_URL,
                        "author": {"@type": "Person", "name": "Roshan Hacker"},
                        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                    },
                    {
                        "@type": "FAQPage",
                        "mainEntity": [
                            {
                                "@type": "Question",
                                "name": "What is RedCode CLI?",
                                "acceptedAnswer": {
                                    "@type": "Answer",
                                    "text": "RedCode CLI is a terminal and web coding agent for Linux ARM64 (glibc and musl) with Chat, Plan, and Build modes, 16 built-in skills, 23 slash workflows, and verified standalone releases."
                                },
                            },
                            {
                                "@type": "Question",
                                "name": "How do I install RedCode CLI on Linux ARM64?",
                                "acceptedAnswer": {
                                    "@type": "Answer",
                                    "text": "Download redcode-linux-arm64.tar.gz (or redcode-linux-arm64-musl.tar.gz on Alpine with libstdc++) and SHA256SUMS from red-code-cli/redcodecli GitHub Releases, verify with sha256sum -c SHA256SUMS --ignore-missing, extract to ~/.redcode/bin, and add it to PATH."
                                },
                            },
                            {
                                "@type": "Question",
                                "name": "How do I update RedCode CLI?",
                                "acceptedAnswer": {
                                    "@type": "Answer",
                                    "text": "Run /update inside the TUI or redcode upgrade from the shell. The updater fetches matching Linux ARM64 releases from red-code-cli/redcodecli, verifies SHA256SUMS, and replaces the binary atomically."
                                },
                            },
                            {
                                "@type": "Question",
                                "name": "What is the default agent and Web UI port in RedCode CLI?",
                                "acceptedAnswer": {
                                    "@type": "Answer",
                                    "text": "The default primary agent is Chat (websearch-only for safety; switch to Plan or Build for code inspection and edits). The default Web UI port is 4444 and the default workspace is ~/redcode-workspace."
                                },
                            },
                        ],
                    },
                ],
            }
            breadcrumb_html = ""
        else:
            ld_data = {
                "@context": "https://schema.org",
                "@graph": [
                    {
                        "@type": "TechArticle",
                        "headline": title,
                        "description": meta_desc,
                        "url": canonical,
                        "dateModified": BUILD_DATE,
                        "inLanguage": "en",
                        "mainEntityOfPage": canonical,
                        "isPartOf": {"@type": "WebSite", "name": "RedCode Docs", "url": f"{SITE_URL}/"},
                        "author": {"@type": "Person", "name": "Roshan Hacker"},
                        "publisher": {"@type": "Organization", "name": "RedCode", "url": f"{SITE_URL}/"},
                    },
                    {
                        "@type": "BreadcrumbList",
                        "itemListElement": [
                            {"@type": "ListItem", "position": 1, "name": "Docs", "item": f"{SITE_URL}/"},
                            {"@type": "ListItem", "position": 2, "name": group, "item": canonical},
                            {"@type": "ListItem", "position": 3, "name": title, "item": canonical},
                        ],
                    },
                ],
            }
            breadcrumb_html = (
                f'<nav class="breadcrumb" aria-label="Breadcrumb">'
                f'<a href="/">Docs</a><span>/</span><span>{html.escape(group)}</span>'
                f'<span>/</span><span>{html.escape(title)}</span></nav>'
            )
        ld_json = json.dumps(ld_data, ensure_ascii=False).replace("</", r"<\/")
        full_title = "RedCode Docs — Official RedCode CLI Documentation" if url == "/" else f"{title} · RedCode Docs"

        page = f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(full_title)}</title>
  <meta name="description" content="{html.escape(meta_desc, quote=True)}">
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
  <meta name="theme-color" content="#fbfaf8" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#0d0f0e" media="(prefers-color-scheme: dark)">{gsc_meta}
  <link rel="canonical" href="{html.escape(canonical, quote=True)}">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="manifest" href="/site.webmanifest">
  <link rel="alternate" type="text/plain" title="LLMs Index" href="/llms.txt">
  <meta property="og:type" content="{"website" if url == "/" else "article"}">
  <meta property="og:site_name" content="RedCode Docs">
  <meta property="og:title" content="{html.escape(full_title, quote=True)}">
  <meta property="og:description" content="{html.escape(meta_desc, quote=True)}">
  <meta property="og:url" content="{html.escape(canonical, quote=True)}">
  <meta property="og:locale" content="en_US">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="{html.escape(full_title, quote=True)}">
  <meta name="twitter:description" content="{html.escape(meta_desc, quote=True)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400..700&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/styles.css">
  {THEME_INIT}
  <script type="application/ld+json">{ld_json}</script>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>

  <header class="topbar">
    <div class="topbar-inner">
      <button class="icon-btn menu-btn" id="menu-toggle" type="button" aria-label="Open navigation" aria-expanded="false" aria-controls="sidebar">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
      </button>

      <a class="brand" href="/">
        <span class="brand-mark" aria-hidden="true"><span class="brand-rc">RC</span></span>
        <span class="brand-name">RedCode</span>
        <span class="brand-badge">v{REDCODE_VERSION}</span>
      </a>

      <span class="topbar-sep" aria-hidden="true"></span>

      <nav class="topnav" aria-label="Secondary">
        <a href="/">Docs</a>
        <a href="/tools/">Tools</a>
        <a href="/llms.txt">llms.txt</a>
        <a href="/changelog/">Changelog</a>
      </nav>

      <div class="topbar-spacer"></div>

      <button class="search-trigger" id="search-open" type="button" aria-label="Search documentation">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
        <span class="label">Search docs</span>
        <span class="keys"><kbd>&#8984;</kbd><kbd>K</kbd></span>
      </button>

      <div class="topbar-actions">
        <a class="icon-btn" href="{REPO_URL}/releases/latest" target="_blank" rel="noopener noreferrer" aria-label="GitHub releases">
          <svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2C6.48 2 2 6.58 2 12.25c0 4.53 2.87 8.37 6.84 9.73.5.1.68-.22.68-.49v-1.7c-2.78.62-3.37-1.37-3.37-1.37-.45-1.18-1.1-1.5-1.1-1.5-.9-.63.07-.62.07-.62 1 .07 1.53 1.05 1.53 1.05.88 1.55 2.3 1.1 2.86.84.09-.66.35-1.1.63-1.36-2.22-.26-4.56-1.14-4.56-5.05 0-1.12.39-2.03 1.03-2.75-.1-.26-.45-1.3.1-2.7 0 0 .84-.28 2.75 1.05a9.4 9.4 0 0 1 5 0c1.9-1.33 2.74-1.05 2.74-1.05.55 1.4.2 2.44.1 2.7.64.72 1.03 1.63 1.03 2.75 0 3.92-2.35 4.79-4.58 5.04.36.32.68.94.68 1.9v2.81c0 .27.18.6.69.49A10.03 10.03 0 0 0 22 12.25C22 6.58 17.52 2 12 2Z"/></svg>
        </a>
        <button class="icon-btn" id="theme-toggle" type="button" aria-label="Toggle colour theme">
          <svg class="icon-moon" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5Z"/></svg>
          <svg class="icon-sun" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M19.1 4.9l-1.4 1.4M6.3 17.7l-1.4 1.4"/></svg>
        </button>
      </div>
    </div>
    <div class="progress" aria-hidden="true"><span id="progress-bar"></span></div>
  </header>

  <div class="shell">
    <div class="backdrop" id="backdrop" aria-hidden="true"></div>

    <aside class="sidebar" id="sidebar" aria-label="Documentation navigation">
      {render_sidebar(rel)}
      <div class="sidebar-foot">
        <a href="{REPO_URL}/releases/latest" target="_blank" rel="noopener noreferrer">GitHub Releases</a>
        <a href="/llms.txt">llms.txt</a>
        <a href="/sitemap.xml">Sitemap</a>
        <span style="margin-top:4px;opacity:.75">Proprietary software &middot; &copy; Roshan Hacker</span>
      </div>
    </aside>

    <main class="main" id="main">
      <div class="main-inner">
        <div class="content-col">
          <article class="page">
            {breadcrumb_html}
            <div class="prose">
              {head_html}
              {desc_html}
              {html_body}
            </div>
          </article>

          <footer class="page-footer">
            <span class="stamp">RedCode CLI docs &middot; v{REDCODE_VERSION} &middot; {BUILD_DATE}</span>
            <span><a href="/llms.txt">llms.txt</a> &middot; <a href="/sitemap.xml">Sitemap</a> &middot; <a href="/changelog/">Changelog</a></span>
          </footer>
        </div>

        {toc_block}
      </div>
    </main>
  </div>

  <div class="search-modal" id="search-modal" hidden>
    <div class="search-backdrop" data-close-search></div>
    <div class="search-panel" role="dialog" aria-modal="true" aria-label="Search documentation">
      <div class="search-input-row">
        <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
        <input id="search-input" type="text" placeholder="Search pages and headings&hellip;" autocomplete="off" spellcheck="false" aria-label="Search documentation">
        <kbd>Esc</kbd>
      </div>
      <div class="search-results" id="search-results"></div>
      <div class="search-foot">
        <span><kbd>&uarr;</kbd><kbd>&darr;</kbd> navigate</span>
        <span><kbd>&crarr;</kbd> open</span>
        <span style="margin-left:auto"><kbd>Esc</kbd> close</span>
      </div>
    </div>
  </div>

  <script src="/app.js" defer></script>
</body>
</html>
"""
        dest = rel_to_out(rel)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page, encoding="utf-8")

    (OUT_DIR / "search-index.json").write_text(
        json.dumps(search_index, ensure_ascii=False),
        encoding="utf-8",
    )

    # SEO / AEO / GEO static assets
    (OUT_DIR / "favicon.svg").write_text(FAVICON_SVG, encoding="utf-8")
    (OUT_DIR / "site.webmanifest").write_text(
        json.dumps(
            {
                "name": "RedCode Docs",
                "short_name": "RedCode",
                "description": "Official documentation for RedCode CLI on Linux ARM64.",
                "start_url": "/",
                "display": "standalone",
                "background_color": "#101114",
                "theme_color": "#ff4655",
                "icons": [{"src": "/favicon.svg", "sizes": "any", "type": "image/svg+xml"}],
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    sitemap_urls = []
    for _group, _label, rel in ordered:
        url = rel_to_url(rel)
        prio = "1.0" if url == "/" else ("0.9" if rel in CORE_LLMS_FULL else "0.7")
        sitemap_urls.append(
            f"  <url>\n"
            f"    <loc>{html.escape(SITE_URL + url)}</loc>\n"
            f"    <lastmod>{BUILD_DATE}</lastmod>\n"
            f"    <changefreq>weekly</changefreq>\n"
            f"    <priority>{prio}</priority>\n"
            f"  </url>"
        )
    (OUT_DIR / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(sitemap_urls)
        + "\n</urlset>\n",
        encoding="utf-8",
    )

    (OUT_DIR / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\n"
        "User-agent: Googlebot\nAllow: /\n\n"
        "User-agent: Bingbot\nAllow: /\n\n"
        "User-agent: GPTBot\nAllow: /\n\n"
        "User-agent: OAI-SearchBot\nAllow: /\n\n"
        "User-agent: ClaudeBot\nAllow: /\n\n"
        "User-agent: PerplexityBot\nAllow: /\n\n"
        "User-agent: Google-Extended\nAllow: /\n\n"
        f"Sitemap: {SITE_URL}/sitemap.xml\n"
        f"Host: {SITE_URL}\n",
        encoding="utf-8",
    )

    full_parts = [
        f"# RedCode CLI — Full Core Documentation (v{REDCODE_VERSION})",
        f"> Canonical site: {SITE_URL}/",
        f"> GitHub releases: {REPO_URL}/releases/latest",
        f"> Schemas: {SITE_URL}/schema/config.json | {SITE_URL}/schema/cli.json | {SITE_URL}/schema/desktop-theme.json",
        "",
    ]
    for rel in CORE_LLMS_FULL:
        fp = ROOT / rel
        if fp.exists():
            full_parts.append(f"\n---\n## Source: {SITE_URL}{rel_to_url(rel)} ({rel})\n")
            full_parts.append(fp.read_text(encoding="utf-8").strip())
    (OUT_DIR / "llms-full.txt").write_text("\n".join(full_parts) + "\n", encoding="utf-8")

    # Custom 404 page
    (OUT_DIR / "404.html").write_text(
        """<!doctype html>
<html lang="en" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Not Found \u00b7 RedCode Docs</title>
  <meta name="robots" content="noindex">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="stylesheet" href="/styles.css">
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <a class="brand" href="/">
        <span class="brand-mark" aria-hidden="true"><span class="brand-rc">RC</span></span>
        <span class="brand-name">RedCode</span>
      </a>
    </div>
  </header>
  <main class="main" style="max-width:640px;margin:96px auto;padding:0 24px;">
    <div class="prose">
      <h1>Page not found</h1>
      <p class="page-desc">That documentation page does not exist or has moved.</p>
      <p><a href="/">Return to RedCode Docs</a> &middot; <a href="/llms.txt">llms.txt</a> &middot; <a href="/sitemap.xml">Sitemap</a></p>
    </div>
  </main>
</body>
</html>
""",
        encoding="utf-8",
    )

    print(f"Built {len(ordered)} HTML pages into {OUT_DIR}")


if __name__ == "__main__":
    build()
