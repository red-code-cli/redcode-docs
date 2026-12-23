---
title: Changelog
description: Full release history for RedCode CLI, from v2.6.0 back to v2.4.18 — plugin registry, prompt files, cancel, classify, cross-session, repl and gateway discovery.
---

# Changelog

Official release history for **RedCode CLI** (developed by **Roshan Hacker**). RedCode checks this page and [`llms.txt`](/llms.txt) when answering version and feature questions, so it is written to be read by both people and machines.

## v2.6.0

The largest release so far: a plugin registry, external prompt files, four new tools and a clean licensing pass.

| Area | Change |
|---|---|
| Plugin registry | `RedcodePrePlugins` and `RedcodeProviderPlugins` centralised in `redcode-plugins.ts` |
| Skills | Hardcoded built-in skill packs removed |
| Prompts | All system prompts moved to external `.txt` files |
| Tools | `cancel`, `classify`, cross-session, `redcode.repl` added |
| Providers | `GatewayDiscoveryPlugin` auto-discovers gateway models |
| Agents | Default `subagent_depth` raised from `1` to `2` |

### Details

- **Internal plugin registry** (`packages/core/src/plugin/redcode-plugins.ts`): `RedcodePrePlugins` and `RedcodeProviderPlugins` are spread into `internal.ts`, so future internal tools, commands, hooks and provider plugins plug in with one file and one registry line.
- **Hardcoded built-in skills removed:** `registerBuiltinSkills(editor)` is gone from `skill.ts`. Only the auto-invoked `redcode` live-docs skill plus user (`.redcode/skills/`, `~/.config/redcode/skills/`), plugin and MCP skills load.
- **Zero hardcoded inline system prompts:** prompts moved to external files (`system.txt`, `chat.txt`, `persistent.txt`, `claude-agent.txt`, `anthropic.txt`, `gpt.txt`, `gpt-6.2.txt`, `gpt-astra.txt`, `gpt-astra-6.3.txt`, `kimi.txt`, `meta.txt`, `meta-ember.txt`, `trinity.txt`), synced from OpenCode `v2.6.7` and branded as RedCode.
- **`redcode.md` self-documentation skill fixed:** rebuilt from `opencode.md` (`v2.6.7`), pointing at <https://redcode-docs.netlify.app/>, with auto-invocation restored and `apply_full_rewrites` overwrite disabled.
- **Four adapted `v2.6.x` features, zero tool collisions:**
  - `cancel` (`redcode.tool.cancel`) — cancels caller-owned background jobs and direct child subagent trees.
  - `persistent` (`redcode.persistent`) — `/persistent [on|off|status]` and the `#persistent` variant hook.
  - `CodeModeRepl` (`redcode.repl`) — bounded per-session JSON store (64 keys / 256 KiB per key / 2 MiB per session).
  - `GatewayDiscoveryPlugin` (`redcode.provider.gateway-discovery`) — discovers models from OpenAI-compatible gateways.
- **Additional ports:** `classify`, cross-session (`redcode.session.create`, `redcode.session.prompt`), and default `subagent_depth` `2`.
- **Update, restart and npm animations:** RedCode `[RC]` crimson icon, animated restart/reconnect screen (`◆ REDCODE`), update dialog, and an npm uninstall progress animation (`preuninstall`); `npm/redcode-cli` upgraded to `v2.6.0`.
- **Proprietary licensing and security docs:** open-source and MIT claims removed across package metadata and documentation (`UNLICENSED`, all rights reserved, © Roshan Hacker), security guidance tightened.
- **Clean docs rebuild:** stub and unused pages removed; every page synced to verified `v2.6.0` behaviour.

## v2.5.4

- Long assistant and agent outputs collapse by default in the TUI and Web UI, expanding only on tap.
- Tapping anywhere in the TUI prompt row or Web UI composer focuses the input and opens the soft keyboard on touch devices (`inputMode="text"`).
- `@` / `/` mention context badges and skill notice rows hidden from user messages while full context still reaches the model.

## v2.5.3

- Worktree error reporting, non-Git and unborn `HEAD` handling, `KeyedMutex` synchronisation.
- `redcode` and `redcode.session` Code Mode namespaces.

## v2.5.2

- `db_intel` closes its database in `try/finally`; `test_mutate` gained `AbortSignal` and restore.
- Updater `tar` timeout and exact `SHA256SUMS` verification in `npm/redcode-cli`.

## v2.5.1

- Added `REDCODE_DISABLE_FREE_MODELS`, `REDCODE_CLAUDE_PATH`, `REDCODE_LOG_LEVEL`, `REDCODE_PRINT_LOGS`.
- Added `metadata.redcode/autoinvoke`, `x-redcode-directory` and `redcode:///` URI support.

## v2.5.0 – v2.4.18

- GitHub Releases `/update` workflow with checksum verification.
- Question and file-conflict fixes, the Obsidian TUI with the default `chat` agent, WebSearch Hindi/Hinglish repair.
- Full intelligence and verification tool suite.

## Related

- [Quickstart](/quickstart/) — install or update to the current release.
- [Server Plugins](/build/plugins/server/) — the registry introduced in `v2.6.0`.
- [Tools](/tools/) — the tools added in this release.

RedCode is proprietary software. © Roshan Hacker. All rights reserved.
