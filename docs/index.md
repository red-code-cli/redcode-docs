---
title: RedCode CLI Documentation
description: Official documentation for RedCode CLI v2.6.0 — a Linux ARM64 coding agent with Chat, Plan and Build modes, a shared background server on port 4444, and an embedded Web UI.
---

# RedCode CLI Documentation

**RedCode CLI** is a coding agent for **Linux ARM64** (`glibc` and `musl`) that runs in the terminal and in the browser. It ships an Obsidian-style terminal UI, an embedded Web UI, a shared background server, native code intelligence tools, MCP support and an internal plugin registry. Version `v2.6.0`, developed by **Roshan Hacker**.

## What RedCode CLI is

| Question | Answer |
|---|---|
| What is it? | A terminal and web coding agent for Linux ARM64 |
| Executable | `redcode` |
| Current version | `v2.6.0` |
| Supported platforms | Linux ARM64 (`glibc`, `musl`) |
| Default agent | `chat` |
| Default workspace | `~/redcode-workspace` |
| Default server port | `4444` |
| Licence | Proprietary, © Roshan Hacker |

RedCode is built around three ideas: the agent should be able to *read* your repository properly, it should be able to *plan* before it writes, and it should be *inspectable* — which is why the server, the tools and the prompts are documented rather than hidden.

## Key defaults

| Setting | Default |
|---|---|
| Executable | `redcode` |
| Version | `v2.6.0` |
| Default primary agent | `chat` |
| Primary modes | `chat`, `plan`, `build` |
| Default workspace | `~/redcode-workspace` (`REDCODE_WORKSPACE_DIR`) |
| Default server port | `4444` (`redcode serve`) |
| Global config | `~/.config/redcode/redcode.json(c)` |
| Project config | `.redcode/redcode.json(c)` or `redcode.json(c)` |
| CLI/TUI settings | `~/.config/redcode/cli.json` (`REDCODE_CLI_CONFIG_CONTENT`) |
| Logs | `~/.local/share/redcode/log/redcode.log` |
| Database | `~/.local/share/redcode/redcode.db` |

## Modes at a glance

| Mode | Use it for | Can write files? |
|---|---|---|
| `chat` | Questions, explanations, research | No |
| `plan` | Investigation and step-by-step planning | No |
| `build` | Implementation, refactors and verification | Yes |

Read [Agents & Modes](/agents/) for the full permission matrix.

## Start here

- [Quickstart](/quickstart/) — install RedCode CLI and run your first prompt.
- [Platform Support](/platforms/) — which Linux ARM64 build you need.
- [Configuration](/config/) — config file locations and the keys that matter.
- [Server](/server/) — the shared background service on port `4444`.
- [Tools](/tools/) — every native tool and the Code Mode namespace.
- [Providers & Gateway Discovery](/providers/) — models, gateways and discovery.
- [Troubleshooting](/troubleshooting/) — diagnose the service, logs and sessions.

## Frequently asked questions

### What is RedCode CLI?

RedCode CLI is a proprietary coding agent for Linux ARM64 with three modes (`chat`, `plan`, `build`), 19 core tools plus a code intelligence suite, an embedded Web UI on port `4444`, and MCP and plugin support. It is developed by Roshan Hacker and is not open source.

### Is RedCode CLI free?

RedCode CLI is proprietary software licensed under an all-rights-reserved model (`UNLICENSED` in package metadata). The CLI itself does not charge for model usage — you connect your own provider or gateway and pay that provider directly.

### Does RedCode run on macOS or Windows?

No. RedCode publishes Linux ARM64 binaries only, in `glibc` and `musl` variants. On Windows you can run it inside WSL on an ARM64 host, or in a container that matches one of those targets.

### How do I update RedCode CLI?

Run `/update` inside the TUI. RedCode checks the `red-code-cli/redcodecli` GitHub Releases, verifies the download against `SHA256SUMS` and replaces the binary in place. See [Quickstart](/quickstart/#update).

### Where are the docs for AI agents?

Point an agent at [`llms.txt`](/llms.txt) for a compact index, or [`llms-full.txt`](/llms-full.txt) for the full corpus in one file. Both are plain text and safe to fetch without JavaScript.

## About these docs

Every page here is written against verified `v2.6.0` behaviour. Where a feature arrived in a specific release, the version is stated on the page. For version and feature questions, this site and the [Changelog](/changelog/) are the source of truth.

RedCode is proprietary software. © Roshan Hacker. All rights reserved.
