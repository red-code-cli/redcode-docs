#!/usr/bin/env python3
"""Sync English docs from upstream OpenCode source tree and adapt all paths,
CLI commands, config names, ports, and branding to Redcode while keeping
@opencode/client, client metadata, and opencode provider contracts intact.
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

RAW_BASE = "https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs"

EXCLUDED_LOCALES = {
    "ar",
    "br",
    "da",
    "de",
    "es",
    "fr",
    "it",
    "ja",
    "ko",
    "no",
    "pl",
    "ru",
    "th",
    "tr",
    "uk",
    "zh",
    "zht",
}

# Exact tokens that must stay untouched (API client, client metadata, schema URLs, provider IDs).
PROTECTED_TOKENS = [
    "https://opencode.ai/oauth/opencode/client.json",
    "https://opencode.ai/config.json",
    "https://opencode.ai/v2/cli.json",
    "https://opencode.ai/theme.json",
    "https://opencode.ai/console",
    "https://opencode.ai/zen",
    "https://github.com/anomalyco/opencode",
    "anomalyco/opencode",
    "@opencode/client/effect/service",
    "@opencode/client/effect",
    "@opencode/client/promise",
    "@opencode/client/solid",
    "@opencode/client",
    "@opencode/plugin",
    "@opencode/schema",
    "@opencode/sdk",
    "OpenCodeClient",
    "OpenCodeEvent",
    "opencode:///api/",
    "tools.opencode.",
    "x-opencode-directory",
    "x-opencode-instructions-skills",
    "x-opencode-event-watches",
    "opencode-cli",
    "opencode-go",
]


def mask_protected(text: str) -> tuple[str, dict[str, str]]:
    mapping: dict[str, str] = {}
    for idx, token in enumerate(sorted(PROTECTED_TOKENS, key=len, reverse=True)):
        placeholder = f"__PROTECTED_TOKEN_{idx}__"
        if token in text:
            mapping[placeholder] = token
            text = text.replace(token, placeholder)
    return text, mapping


def unmask_protected(text: str, mapping: dict[str, str]) -> str:
    for placeholder, token in mapping.items():
        text = text.replace(placeholder, token)
    return text


def rewrite_doc_links(text: str, existing_slugs: set[str]) -> str:
    # Rewrite explicit opencode.ai/docs links to raw redcode-docs markdown URLs.
    text = text.replace("https://opencode.ai/docs/llms.txt", f"{RAW_BASE}/llms.txt")
    text = text.replace("https://opencode.ai/docs/openapi.json", f"{RAW_BASE}/api.md")

    def replace_full_url(match: re.Match[str]) -> str:
        slug = match.group(1).strip("/")
        anchor = match.group(2) or ""
        if not slug:
            return f"{RAW_BASE}/index.md{anchor}"
        return f"{RAW_BASE}/{slug}.md{anchor}"

    text = re.sub(
        r"https://opencode\.ai/docs/([A-Za-z0-9_./-]*?)(#[-A-Za-z0-9_]+)?(?=[)\s>\"'`]|$)",
        replace_full_url,
        text,
    )
    text = text.replace("https://opencode.ai/docs/", f"{RAW_BASE}/index.md")
    text = text.replace("https://opencode.ai/docs", f"{RAW_BASE}/index.md")

    # Rewrite relative docs links like ](/config) or ](/cli/keybinds#leader)
    def replace_rel_link(match: re.Match[str]) -> str:
        raw_slug = match.group(1).strip("/")
        anchor = match.group(2) or ""
        if raw_slug.startswith("docs/"):
            raw_slug = raw_slug[len("docs/") :]
        if raw_slug == "" or raw_slug == "docs":
            target = "index.md"
        elif raw_slug in existing_slugs:
            target = f"{raw_slug}.md"
        elif f"{raw_slug}/index" in existing_slugs:
            target = f"{raw_slug}/index.md"
        else:
            target = f"{raw_slug}.md"
        return f"]({RAW_BASE}/{target}{anchor})"

    text = re.sub(r"\]\(/([A-Za-z0-9_./-]*?)(#[-A-Za-z0-9_]+)?\)", replace_rel_link, text)
    return text


def rebrand_markdown(text: str, existing_slugs: set[str]) -> str:
    text, mapping = mask_protected(text)
    text = rewrite_doc_links(text, existing_slugs)

    # Filesystem, DB, log, and config paths
    path_replacements = [
        ("~/.config/opencode/", "~/.config/redcode/"),
        ("~/.config/opencode", "~/.config/redcode"),
        ("$XDG_CONFIG_HOME/opencode/", "$XDG_CONFIG_HOME/redcode/"),
        ("$XDG_CONFIG_HOME/opencode", "$XDG_CONFIG_HOME/redcode"),
        ("~/.local/share/opencode/", "~/.local/share/redcode/"),
        ("~/.local/share/opencode", "~/.local/share/redcode"),
        ("~/.local/state/opencode/", "~/.local/state/redcode/"),
        ("~/.local/state/opencode", "~/.local/state/redcode"),
        ("/Library/Application Support/opencode", "/Library/Application Support/redcode"),
        ("/etc/opencode", "/etc/redcode"),
        ("ai.opencode.managed.plist", "ai.redcode.managed.plist"),
        ("opencode.jsonc", "redcode.jsonc"),
        ("opencode.json", "redcode.json"),
        (".opencode/", ".redcode/"),
        ('".opencode"', '".redcode"'),
        ("`.opencode`", "`.redcode`"),
        ("opencode.db", "redcode.db"),
        ("opencode.log", "redcode.log"),
        ("opencode-desktop.log", "redcode-desktop.log"),
        ("127.0.0.1:4096", "127.0.0.1:4444"),
        ("localhost:4096", "localhost:4444"),
        ("--port 4096", "--port 4444"),
    ]
    for old, new in path_replacements:
        text = text.replace(old, new)

    # CLI commands and flags
    cli_verbs = (
        "run|serve|mcp|service|api|auth|upgrade|uninstall|mini|acp|pair|reload|models|session|plugin|"
        "debug|web|completion|attach|agent|stats|--version|-v|--help|-h|--standalone|--port"
    )
    text = re.sub(rf"\bopencode(\s+(?:{cli_verbs}))\b", r"redcode\1", text)
    text = text.replace("`opencode`", "`redcode`")
    text = re.sub(r"^(\$ )?opencode$", r"\1redcode", text, flags=re.MULTILINE)
    text = text.replace("OPENCODE_CONFIG_DIR", "REDCODE_CONFIG_DIR")
    text = text.replace("OPENCODE_CONFIG_CONTENT", "REDCODE_CONFIG_CONTENT")
    text = text.replace("OPENCODE_CLI_CONFIG_CONTENT", "REDCODE_CLI_CONFIG_CONTENT")
    text = text.replace("OPENCODE_PASSWORD", "REDCODE_PASSWORD")
    text = text.replace("OPENCODE_SERVER_PASSWORD", "REDCODE_SERVER_PASSWORD")
    text = text.replace("OPENCODE_DB", "REDCODE_DB")

    # Product branding
    text = text.replace("OpenCode", "Redcode")
    text = text.replace("Opencode", "Redcode")
    text = text.replace("https://redcode.ai/v1/docs/", "https://opencode.ai/v1/docs/")

    text = unmask_protected(text, mapping)
    return text


def sync(src_root: Path, out_root: Path) -> None:
    content_dir = src_root / "services" / "site" / "src" / "docs" / "content"
    api_dir = src_root / "packages" / "core" / "src" / "plugin" / "skill" / "opencode"
    docs_out = out_root / "docs"
    if docs_out.exists():
        shutil.rmtree(docs_out)
    docs_out.mkdir(parents=True, exist_ok=True)

    # Collect English MDX docs
    mdx_files: list[tuple[str, Path]] = []
    for path in sorted(content_dir.rglob("*.mdx")):
        rel = path.relative_to(content_dir)
        if rel.parts[0] in EXCLUDED_LOCALES:
            continue
        slug = rel.with_suffix("").as_posix()
        mdx_files.append((slug, path))

    existing_slugs = {slug for slug, _ in mdx_files}
    llms_entries: list[tuple[str, str]] = []

    for slug, src_path in mdx_files:
        raw = src_path.read_text(encoding="utf-8")
        title_match = re.search(r'^title:\s*["\']?(.+?)["\']?\s*$', raw, flags=re.MULTILINE)
        title = title_match.group(1).strip() if title_match else slug
        title = title.replace("OpenCode", "Redcode").replace("Opencode", "Redcode")
        converted = rebrand_markdown(raw, existing_slugs)

        out_path = docs_out / f"{slug}.md"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(converted, encoding="utf-8")

        # Also mirror foo/index.md -> foo.md for clean link resolution
        if slug.endswith("/index"):
            alias_slug = slug[: -len("/index")]
            alias_path = docs_out / f"{alias_slug}.md"
            alias_path.parent.mkdir(parents=True, exist_ok=True)
            alias_path.write_text(converted, encoding="utf-8")

        llms_entries.append((title, f"{RAW_BASE}/{slug}.md"))

    # Copy & adapt built-in API markdown reference
    if api_dir.is_dir():
        for md_path in sorted(api_dir.rglob("*.md")):
            rel = md_path.relative_to(api_dir)
            converted = rebrand_markdown(md_path.read_text(encoding="utf-8"), existing_slugs)
            dest = docs_out / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(converted, encoding="utf-8")
            llms_entries.append((f"API: {rel.with_suffix('').as_posix()}", f"{RAW_BASE}/{rel.as_posix()}"))

    llms_lines = [
        "# Redcode Documentation",
        "",
        "> Official documentation for using, configuring, and extending Redcode CLI (`redcode`, port `4444`, `~/.config/redcode`, `redcode.json`, `.redcode/`, `redcode.db`).",
        "",
        "## Pages",
        "",
    ]
    for title, url in llms_entries:
        llms_lines.append(f"- [{title}]({url})")
    (docs_out / "llms.txt").write_text("\n".join(llms_lines) + "\n", encoding="utf-8")

    readme_lines = [
        "# Redcode Docs",
        "",
        "Documentation for **Redcode CLI** (`redcode`, default port `4444`, config at `~/.config/redcode/redcode.json(c)` and project `.redcode/`).",
        "",
        f"- Agent index (`llms.txt`): {RAW_BASE}/llms.txt",
        "- Redcode CLI repo: https://github.com/red-code-cli/redcodecli",
        "",
        "## Documentation Index",
        "",
    ]
    for title, url in llms_entries:
        rel_link = url.replace(f"{RAW_BASE}/", "docs/")
        readme_lines.append(f"- [{title}]({rel_link})")
    (out_root / "README.md").write_text("\n".join(readme_lines) + "\n", encoding="utf-8")
    print(f"Synced {len(llms_entries)} documentation file(s) into {docs_out}")


def main() -> int:
    src = Path(sys.argv[1] if len(sys.argv) > 1 else "upstream").resolve()
    out = Path(sys.argv[2] if len(sys.argv) > 2 else ".").resolve()
    sync(src, out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
