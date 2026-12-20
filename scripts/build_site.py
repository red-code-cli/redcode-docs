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
REDCODE_VERSION = "2.5.1"
BUILD_DATE = datetime.now(timezone.utc).strftime("%Y-%m-%d")
GSC_VERIFICATION = os.environ.get("GSC_VERIFICATION", "7DSAh1mScvsPquHmPYGdvwdsNh6ZRRWQO06CZdfEyMU").strip()
RAW_PREFIX = "https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/"

FAVICON_SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="14" fill="#101114"/>
  <rect x="4" y="4" width="56" height="56" rx="11" fill="none" stroke="#ff4655" stroke-width="3"/>
  <text x="32" y="41" text-anchor="middle" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="26" font-weight="800" fill="#ff4655">RC</text>
</svg>
'''

CORE_LLMS_FULL = [
    "docs/index.md",
    "docs/quickstart.md",
    "docs/platforms.md",
    "docs/workspaces.md",
    "docs/agents.md",
    "docs/tools.md",
    "docs/skills.md",
    "docs/commands.md",
    "docs/config.md",
    "docs/providers.md",
    "docs/websearch.md",
    "docs/cli/index.md",
    "docs/cli/commands.md",
    "docs/cli/tui.md",
    "docs/cli/web.md",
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
        ("Migrate from V1", "docs/migrate-v1.md"),
    ]),
    ("Configuration", [
        ("Config", "docs/config.md"),
        ("Workspaces", "docs/workspaces.md"),
        ("Permissions", "docs/permissions.md"),
        ("Providers", "docs/providers.md"),
        ("Models", "docs/models.md"),
        ("Instructions", "docs/instructions.md"),
        ("References", "docs/references.md"),
        ("Network", "docs/network.md"),
        ("Policies", "docs/policies.md"),
        ("Enterprise", "docs/enterprise.md"),
        ("Themes", "docs/themes.md"),
        ("Formatters", "docs/formatters.md"),
        ("Snapshots", "docs/snapshots.md"),
        ("Warming", "docs/warming.md"),
        ("Compaction", "docs/compaction.md"),
    ]),
    ("Using RedCode", [
        ("CLI Introduction", "docs/cli/index.md"),
        ("CLI Commands", "docs/cli/commands.md"),
        ("Terminal UI (TUI)", "docs/cli/tui.md"),
        ("Web UI", "docs/cli/web.md"),
        ("CLI Settings", "docs/cli/config.md"),
        ("Keybinds", "docs/cli/keybinds.md"),
        ("CLI Plugins", "docs/cli/plugins.md"),
        ("CLI Providers", "docs/cli/providers.md"),
        ("CLI Theme", "docs/cli/theme.md"),
        ("ACP", "docs/cli/acp.md"),
        ("Slash Commands", "docs/commands.md"),
        ("Attachments", "docs/attachments.md"),
    ]),
    ("Agents, Tools & Skills", [
        ("Agents", "docs/agents.md"),
        ("Tools", "docs/tools.md"),
        ("Skills", "docs/skills.md"),
        ("Web Search", "docs/websearch.md"),
    ]),
    ("Integrations", [
        ("MCP Servers", "docs/mcp-servers.md"),
        ("Plugins", "docs/plugins.md"),
        ("Claude Agent", "docs/claude-agent.md"),
    ]),
    ("Build & SDK", [
        ("Build on RedCode", "docs/build/index.md"),
        ("JavaScript Client", "docs/build/client/index.md"),
        ("Effect Client", "docs/build/client/effect.md"),
        ("SDK Overview", "docs/build/sdk/index.md"),
        ("Effect SDK", "docs/build/sdk/effect.md"),
        ("Cloudflare", "docs/build/sdk/cloudflare.md"),
        ("Building Plugins", "docs/build/plugins/index.md"),
        ("Server Plugins", "docs/build/plugins/server.md"),
        ("Building TUI Plugins", "docs/build/plugins/cli.md"),
        ("GUI Plugins", "docs/build/plugins/gui/index.md"),
        ("Effect Plugins", "docs/build/plugins/effect.md"),
        ("Effect Plugin RPC", "docs/build/plugins/effect/rpc.md"),
        ("Plugin RPC", "docs/build/plugins/rpc.md"),
        ("Migrate Plugins from V1", "docs/build/plugins/migrate-v1.md"),
    ]),
    ("Troubleshooting & Resources", [
        ("Troubleshooting", "docs/troubleshooting.md"),
        ("Contributing", "CONTRIBUTING.md"),
    ]),
    ("HTTP API Reference", [
        ("API Overview", "docs/api.md"),
        ("agent", "docs/api/agent.md"),
        ("automation", "docs/api/automation.md"),
        ("blob", "docs/api/blob.md"),
        ("command", "docs/api/command.md"),
        ("form", "docs/api/form.md"),
        ("generate", "docs/api/generate.md"),
        ("info", "docs/api/info.md"),
        ("location", "docs/api/location.md"),
        ("model", "docs/api/model.md"),
        ("permission", "docs/api/permission.md"),
        ("project", "docs/api/project.md"),
        ("provider", "docs/api/provider.md"),
        ("skill", "docs/api/skill.md"),
        ("vcs", "docs/api/vcs.md"),
        ("worktree", "docs/api/worktree.md"),
        ("session/index", "docs/api/session/index.md"),
        ("session/active", "docs/api/session/active.md"),
        ("session/agent", "docs/api/session/agent.md"),
        ("session/command", "docs/api/session/command.md"),
        ("session/compact", "docs/api/session/compact.md"),
        ("session/context", "docs/api/session/context.md"),
        ("session/diff", "docs/api/session/diff.md"),
        ("session/fork", "docs/api/session/fork.md"),
        ("session/form", "docs/api/session/form.md"),
        ("session/generate", "docs/api/session/generate.md"),
        ("session/inbox", "docs/api/session/inbox.md"),
        ("session/interrupt", "docs/api/session/interrupt.md"),
        ("session/message", "docs/api/session/message.md"),
        ("session/model", "docs/api/session/model.md"),
        ("session/permission", "docs/api/session/permission.md"),
        ("session/prompt", "docs/api/session/prompt.md"),
        ("session/synthetic", "docs/api/session/synthetic.md"),
        ("session/wait", "docs/api/session/wait.md"),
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
:root {
  --bg: #0f1115;
  --surface: #161920;
  --elevated: #1e222b;
  --border: #2a2f3a;
  --text: #eef0f4;
  --muted: #9aa2b1;
  --accent: #ff4655;
  --accent-soft: rgba(255, 70, 85, 0.14);
  --code-bg: #111319;
  --link: #ff6b77;
  --note: #5fa0ff;
  --tip: #3ecf8e;
  --warning: #e9b949;
  --danger: #ff5c6c;
}
:root[data-theme="light"] {
  --bg: #ffffff;
  --surface: #f6f7f9;
  --elevated: #eef0f4;
  --border: #dde1e8;
  --text: #16181d;
  --muted: #586070;
  --accent: #b42334;
  --accent-soft: rgba(180, 35, 52, 0.08);
  --code-bg: #f3f4f6;
  --link: #b42334;
  --note: #1d4ed8;
  --tip: #0f766e;
  --warning: #a16207;
  --danger: #b42334;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  line-height: 1.65;
  font-size: 15px;
}
a { color: var(--link); text-decoration: none; }
a:hover { text-decoration: underline; }
.topbar {
  position: sticky; top: 0; z-index: 40;
  height: 56px; display: flex; align-items: center; gap: 14px;
  padding: 0 20px; background: var(--bg);
  border-bottom: 1px solid var(--border);
}
.brand {
  display: inline-flex; align-items: center; gap: 9px;
  color: var(--text); font-weight: 700; letter-spacing: 0.02em; font-size: 15px;
  white-space: nowrap;
}
.brand:hover { text-decoration: none; }
.brand-mark {
  display: inline-grid; place-items: center;
  width: 26px; height: 26px; border-radius: 6px;
  background: var(--accent-soft); color: var(--accent);
  border: 1px solid var(--accent); font-size: 12px; font-weight: 800;
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
}
.version-pill {
  font-size: 11px; padding: 2px 7px; border-radius: 999px;
  background: var(--surface); border: 1px solid var(--border); color: var(--muted);
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
}
.search-wrap { position: relative; flex: 1; max-width: 400px; margin-left: auto; }
.search-input {
  width: 100%; height: 34px; padding: 0 12px;
  border-radius: 7px; border: 1px solid var(--border);
  background: var(--surface); color: var(--text); font-size: 13px;
}
.search-input:focus { outline: none; border-color: var(--accent); }
.search-results {
  position: absolute; top: 40px; left: 0; right: 0; max-height: 360px; overflow-y: auto;
  background: var(--surface); border: 1px solid var(--border); border-radius: 8px;
  box-shadow: 0 14px 36px rgba(0,0,0,.35); display: none; z-index: 60;
}
.search-results.open { display: block; }
.search-item {
  display: block; padding: 9px 12px; border-bottom: 1px solid var(--border);
  color: var(--text);
}
.search-item:last-child { border-bottom: 0; }
.search-item:hover { background: var(--elevated); text-decoration: none; }
.search-item strong { display: block; font-size: 13px; }
.search-item small { display: block; font-size: 11px; color: var(--muted); }
.icon-btn {
  height: 34px; padding: 0 10px; border-radius: 7px; cursor: pointer;
  background: var(--surface); border: 1px solid var(--border); color: var(--text);
  font-size: 12px; white-space: nowrap;
}
.icon-btn:hover { border-color: var(--accent); }
.menu-btn { display: none; }
.top-link { font-size: 13px; color: var(--muted); white-space: nowrap; }
.top-link:hover { color: var(--text); }
.layout {
  display: grid; grid-template-columns: 268px minmax(0, 1fr) 216px;
  max-width: 1460px; margin: 0 auto; min-height: calc(100vh - 56px);
}
.sidebar {
  position: sticky; top: 56px; height: calc(100vh - 56px); overflow-y: auto;
  padding: 18px 14px 32px; border-right: 1px solid var(--border);
}
.nav-group { margin-bottom: 18px; }
.nav-group-title {
  font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em;
  color: var(--muted); padding: 4px 10px; margin-bottom: 4px;
}
.nav-link {
  display: block; padding: 5px 10px; border-radius: 6px;
  font-size: 13px; color: var(--muted); line-height: 1.4;
}
.nav-link:hover { color: var(--text); background: var(--surface); text-decoration: none; }
.nav-link.active {
  color: var(--accent); background: var(--accent-soft); font-weight: 600;
}
.content { padding: 32px 44px 72px; max-width: 860px; width: 100%; }
.breadcrumb {
  display: flex; flex-wrap: wrap; align-items: center; gap: 6px;
  font-size: 12px; color: var(--muted); margin-bottom: 12px;
}
.breadcrumb a { color: var(--muted); }
.breadcrumb a:hover { color: var(--text); }
.content h1 { font-size: 2rem; line-height: 1.25; margin: 0 0 10px; letter-spacing: -0.02em; }
.page-desc { color: var(--muted); font-size: 1.02rem; margin: 0 0 24px; }
.content h2 {
  font-size: 1.38rem; margin: 34px 0 12px; padding-bottom: 7px;
  border-bottom: 1px solid var(--border); scroll-margin-top: 72px;
}
.content h3 { font-size: 1.1rem; margin: 24px 0 8px; scroll-margin-top: 72px; }
.content h4 { font-size: 0.98rem; margin: 18px 0 6px; }
.anchor { opacity: 0; color: var(--muted); font-weight: 400; margin-left: 6px; font-size: 0.85em; }
h1:hover .anchor, h2:hover .anchor, h3:hover .anchor { opacity: 1; text-decoration: none; }
.content p, .content ul, .content ol { margin: 0 0 14px; }
.content li { margin: 4px 0; }
.content code {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 0.88em; padding: 2px 5px; border-radius: 4px;
  background: var(--elevated); border: 1px solid var(--border);
}
.code-block {
  margin: 14px 0 18px; border-radius: 8px; overflow: hidden;
  border: 1px solid var(--border); background: var(--code-bg);
}
.code-head {
  display: flex; align-items: center; justify-content: space-between;
  padding: 6px 12px; background: var(--surface); border-bottom: 1px solid var(--border);
  font-size: 11px; color: var(--muted); font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
}
.copy-btn {
  background: transparent; border: 1px solid var(--border); color: var(--muted);
  border-radius: 5px; padding: 2px 8px; font-size: 11px; cursor: pointer;
}
.copy-btn:hover { color: var(--text); border-color: var(--accent); }
.code-block pre { margin: 0; padding: 14px; overflow-x: auto; font-size: 13px; line-height: 1.55; }
.code-block pre code { padding: 0; border: 0; background: transparent; font-size: inherit; }
.table-wrap { overflow-x: auto; margin: 14px 0 18px; border: 1px solid var(--border); border-radius: 8px; }
table { width: 100%; border-collapse: collapse; font-size: 13.5px; }
th, td { padding: 9px 12px; text-align: left; border-bottom: 1px solid var(--border); vertical-align: top; }
tr:last-child td { border-bottom: 0; }
th { background: var(--surface); font-weight: 600; }
.alert {
  margin: 16px 0; padding: 12px 15px; border-radius: 8px;
  background: var(--surface); border: 1px solid var(--border); border-left: 3px solid var(--note);
}
.alert-title { font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; margin-bottom: 4px; color: var(--note); }
.alert-tip { border-left-color: var(--tip); }
.alert-tip .alert-title { color: var(--tip); }
.alert-warning { border-left-color: var(--warning); }
.alert-warning .alert-title { color: var(--warning); }
.alert-caution { border-left-color: var(--danger); }
.alert-caution .alert-title { color: var(--danger); }
.alert p:last-child { margin-bottom: 0; }
blockquote { margin: 14px 0; padding: 2px 14px; border-left: 3px solid var(--border); color: var(--muted); }
hr { border: 0; border-top: 1px solid var(--border); margin: 28px 0; }
.toc {
  position: sticky; top: 56px; height: calc(100vh - 56px); overflow-y: auto;
  padding: 28px 16px; font-size: 12.5px;
}
.toc-title { font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); margin-bottom: 8px; }
.toc a { display: block; padding: 3px 0; color: var(--muted); }
.toc a.lvl-3 { padding-left: 12px; font-size: 12px; }
.toc a:hover { color: var(--text); }
.page-footer {
  margin-top: 44px; padding-top: 18px; border-top: 1px solid var(--border);
  display: flex; justify-content: space-between; flex-wrap: wrap; gap: 10px;
  font-size: 12.5px; color: var(--muted);
}
@media (max-width: 1120px) {
  .layout { grid-template-columns: 248px minmax(0, 1fr); }
  .toc { display: none; }
  .content { padding: 28px 28px 64px; }
}
@media (max-width: 820px) {
  .menu-btn { display: inline-flex; align-items: center; }
  .top-link, .version-pill { display: none; }
  .layout { grid-template-columns: 1fr; }
  .sidebar {
    position: fixed; left: 0; top: 56px; bottom: 0; width: 280px; z-index: 50;
    background: var(--bg); transform: translateX(-100%); transition: transform .18s ease;
  }
  .sidebar.open { transform: translateX(0); box-shadow: 12px 0 32px rgba(0,0,0,.45); }
  .content { padding: 22px 18px 56px; }
}
"""

SCRIPT = """
(function () {
  var root = document.documentElement;
  var saved = localStorage.getItem('rc-theme');
  if (saved === 'light' || saved === 'dark') root.setAttribute('data-theme', saved);
  var tbtn = document.getElementById('theme-toggle');
  if (tbtn) {
    tbtn.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
      root.setAttribute('data-theme', next);
      localStorage.setItem('rc-theme', next);
    });
  }
  var mbtn = document.getElementById('menu-toggle');
  var side = document.getElementById('sidebar');
  if (mbtn && side) {
    mbtn.addEventListener('click', function () { side.classList.toggle('open'); });
    side.addEventListener('click', function (e) { if (e.target.tagName === 'A') side.classList.remove('open'); });
  }
  document.querySelectorAll('[data-copy]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var code = btn.closest('.code-block').querySelector('code').innerText;
      if (navigator.clipboard) {
        navigator.clipboard.writeText(code).then(function () {
          btn.textContent = 'Copied';
          setTimeout(function () { btn.textContent = 'Copy'; }, 1400);
        });
      }
    });
  });
  var input = document.getElementById('search-input');
  var box = document.getElementById('search-results');
  var index = null;
  function loadIndex(cb) {
    if (index) return cb(index);
    fetch('/search-index.json').then(function (r) { return r.json(); }).then(function (data) {
      index = data; cb(index);
    }).catch(function () {});
  }
  if (input && box) {
    input.addEventListener('input', function () {
      var q = input.value.trim().toLowerCase();
      if (!q) { box.classList.remove('open'); box.innerHTML = ''; return; }
      loadIndex(function (items) {
        var hits = items.filter(function (it) {
          return it.t.toLowerCase().indexOf(q) !== -1 || it.d.toLowerCase().indexOf(q) !== -1 || it.u.toLowerCase().indexOf(q) !== -1;
        }).slice(0, 10);
        if (!hits.length) {
          box.innerHTML = '<div class="search-item"><small>No matching pages.</small></div>';
        } else {
          box.innerHTML = hits.map(function (it) {
            return '<a class="search-item" href="' + it.u + '"><strong>' + it.t.replace(/</g,'&lt;') + '</strong><small>' + it.g + ' · ' + it.d.replace(/</g,'&lt;').slice(0, 90) + '</small></a>';
          }).join('');
        }
        box.classList.add('open');
      });
    });
    document.addEventListener('click', function (e) {
      if (!e.target.closest('.search-wrap')) box.classList.remove('open');
    });
    document.addEventListener('keydown', function (e) {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); input.focus(); }
      if (e.key === 'Escape') { box.classList.remove('open'); input.blur(); }
    });
  }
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
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(full_title)}</title>
  <meta name="description" content="{html.escape(meta_desc, quote=True)}">
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
  <meta name="theme-color" content="#101114">{gsc_meta}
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
  <link rel="stylesheet" href="/styles.css">
  <script type="application/ld+json">{ld_json}</script>
</head>
<body>
  <header class="topbar">
    <button class="icon-btn menu-btn" id="menu-toggle" type="button" aria-label="Toggle navigation">Menu</button>
    <a class="brand" href="/"><span class="brand-mark">RC</span>RedCode Docs</a>
    <span class="version-pill">v{REDCODE_VERSION}</span>
    <div class="search-wrap">
      <input class="search-input" id="search-input" type="search" placeholder="Search docs (Ctrl+K)" autocomplete="off" aria-label="Search documentation">
      <div class="search-results" id="search-results"></div>
    </div>
    <a class="top-link" href="/llms.txt">llms.txt</a>
    <a class="top-link" href="{REPO_URL}/releases/latest" target="_blank" rel="noopener noreferrer">Releases</a>
    <a class="top-link" href="{DOCS_REPO_URL}" target="_blank" rel="noopener noreferrer">GitHub</a>
    <button class="icon-btn" id="theme-toggle" type="button" aria-label="Toggle color theme">Theme</button>
  </header>
  <div class="layout">
    <nav class="sidebar" id="sidebar" aria-label="Documentation navigation">{render_sidebar(rel)}</nav>
    <main class="content">
      <article>
        {breadcrumb_html}
        {head_html}
        {desc_html}
        {html_body}
      </article>
      <footer class="page-footer">
        <span>RedCode CLI documentation · v{REDCODE_VERSION}</span>
        <span><a href="/sitemap.xml">Sitemap</a> · <a href="/llms.txt">llms.txt</a> · <a href="{edit_url}" target="_blank" rel="noopener noreferrer">View source</a></span>
      </footer>
    </main>
    {toc_block}
  </div>
  <script src="/app.js"></script>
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
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Not Found · RedCode Docs</title>
  <meta name="robots" content="noindex">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="stylesheet" href="/styles.css">
</head>
<body>
  <main class="content" style="max-width:640px;margin:64px auto;text-align:center;">
    <h1>Page not found</h1>
    <p class="page-desc">That documentation page does not exist or has moved.</p>
    <p><a href="/">Return to RedCode Docs</a> · <a href="/llms.txt">View llms.txt</a></p>
  </main>
</body>
</html>
""",
        encoding="utf-8",
    )

    print(f"Built {len(ordered)} HTML pages into {OUT_DIR}")


if __name__ == "__main__":
    build()
