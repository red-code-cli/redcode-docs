---
title: "Contributing to RedCode Docs"
description: "Repository structure, writing conventions, terminology, and validation checks for redcode-docs."
---

This repository contains the plain Markdown documentation for RedCode CLI. There is no static-site generator or JavaScript build step in this repository.

## Structure

- `README.md` — repository landing page and developer-journey navigation index.
- `docs/` — primary documentation pages organized by topic (`cli/`, `build/`, `console/`, `api/`).
- `docs/llms.txt` — machine-readable page index for coding agents and retrieval tools.

Use `<section>/index.md` for directory landing pages. Do not add a duplicate sibling `<section>.md` file with the same content.

## Terminology

Use consistent names across all pages:

| Concept | Use |
| --- | --- |
| Product name | RedCode |
| CLI application | RedCode CLI |
| Executable | `redcode` |
| Terminal interface | Terminal UI or TUI |
| Browser interface | Web UI |
| Default Web UI port | `4444` |
| Default workspace | `~/redcode-workspace` (`REDCODE_WORKSPACE_DIR`) |

Keep runtime-required package/namespace names exact where the CLI binary requires them (for example `@opencode/client`, `metadata.opencode/autoinvoke`, and the `opencode` / `opencode.session` Code Mode namespaces). Editor schemas are hosted directly at `https://redcode-docs.netlify.app/schema/`.

## Writing rules

- Verify commands, flags, defaults, config keys, agent IDs, skills, and tool names against the actual `red-code-cli/redcodecli` source or release output before documenting them.
- Distinguish verified behavior from unverified or upstream-only features.
- Never commit API keys, tokens, passwords, or private prompts.
- Keep examples runnable and concise; use `jsonc` for examples with comments or trailing commas, and `json` only for strict JSON.
- Avoid hype, filler phrases, fake command outputs, and unsupported reliability guarantees.

## Links

- Use relative Markdown links from `README.md` (for example `docs/agents.md`).
- Inside `docs/`, verify every link resolves to an existing file in this repository (`raw.githubusercontent.com/red-code-cli/redcode-docs/main/...` or relative path). Do not use root-relative site paths like `/api#...`.

## Do not trigger legacy sync automation

`.github/workflows/sync-docs.yml` is a legacy workflow targeting an older upstream version. Do not run it manually or enable it on push, because it can overwrite manual RedCode documentation updates.

## Pre-PR checklist

1. Every internal link points to an existing file.
2. Every fenced code block is balanced and specifies a language.
3. Every `json` code block parses as strict JSON.
4. No stale upstream install URLs, wrong default ports, or secrets were introduced.
5. `README.md` and `docs/llms.txt` both list any newly added page.
