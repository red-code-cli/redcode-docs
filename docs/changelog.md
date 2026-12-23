# Changelog

Official release history for **RedCode CLI** (developed by **Roshan Hacker**). RedCode checks this page and [`llms.txt`](/llms.txt) when answering version and feature questions.

## v2.6.0

- **Internal Plugin Registry (`packages/core/src/plugin/redcode-plugins.ts`):** Centralized `RedcodePrePlugins` and `RedcodeProviderPlugins` registry spread into `internal.ts` so future internal tools, commands, hooks, and provider plugins plug in cleanly with one file and one registry line.
- **Hardcoded Built-in Skills Removed:** Removed `registerBuiltinSkills(editor)` from `skill.ts` so no bloated hardcoded skills are forced into sessions. Only the auto-invoked `redcode` live-docs skill plus user (`.redcode/skills/`, `~/.config/redcode/skills/`), plugin, and MCP skills load.
- **Zero Hardcoded Inline System Prompts:** Moved all system prompts into clean external `.txt` files (`system.txt`, `chat.txt`, `persistent.txt`, `claude-agent.txt`, `anthropic.txt`, `gpt.txt`, `gpt-6.2.txt`, `gpt-astra.txt`, `gpt-astra-6.3.txt`, `kimi.txt`, `meta.txt`, `meta-ember.txt`, `trinity.txt`) synced from OpenCode `v2.6.7` and branded as **RedCode (developed by Roshan Hacker)**.
- **Fixed `redcode.md` Self-Documentation Skill:** Rebuilt from `opencode.md` (`v2.6.7`) pointing to `https://redcode-docs.netlify.app/`, removed `autoinvoke: false`, restored auto-invocation description, and disabled `apply_full_rewrites` overwrite.
- **4 RedCode-Adapted `v2.6.x` Features (zero tool collisions):**
  - `cancel` (`redcode.tool.cancel`) — cancels caller-owned background jobs and direct child subagent trees.
  - `persistent` (`redcode.persistent`) — `/persistent [on|off|status]` command and `#persistent` variant hook using `persistent.txt`.
  - `CodeModeRepl` (`redcode.repl`) — bounded per-session JSON key-value store (`set`, `get`, `delete`, `keys`, `summary`, `clear`; 64 keys / 256 KiB per key / 2 MiB per session).
  - `GatewayDiscoveryPlugin` (`redcode.provider.gateway-discovery`) — auto-discovers models from configured OpenAI-compatible gateways (`discovery: true` + `baseURL` `/models`).
- **Additional `v2.6.x` Ports:** `classify` tool, `cross-session` (`redcode.session.create` & `redcode.session.prompt`), and default `subagent_depth` raised from `1` to `2`.
- **RedCode Update, Restart & npm Animations:** Replaced upstream favicon/notification PNGs with the RedCode `[RC]` crimson icon, added a RedCode animated restart/reconnect screen (`◆ REDCODE`) and update dialog, added `npm` uninstall progress animation (`preuninstall`), and upgraded `npm/redcode-cli` to `v2.6.0`.
- **Proprietary Licensing & Security Docs:** Removed open-source/MIT claims across package metadata and documentation (`UNLICENSED`, all rights reserved, © Roshan Hacker) and tightened security guidance.
- **Clean Docs Rebuild:** Removed stub/unused pages and synced every doc strictly to verified `v2.6.0` functionality.

## v2.5.4

- Long assistant/agent outputs collapse by default in TUI and Web UI (expand only on user tap).
- Tapping anywhere in the TUI prompt row or Web UI composer focuses the input and opens the soft keyboard on touch devices (`inputMode="text"`).
- `@` / `/` mention context badges and skill notice rows hidden from user messages while full context is passed to the model.

## v2.5.3

- Worktree error reporting, non-Git / unborn `HEAD` handling, `KeyedMutex` synchronization, and `redcode` / `redcode.session` Code Mode namespaces.

## v2.5.2

- `db_intel` `try/finally db.close()`, `test_mutate` `AbortSignal` + restore, updater `tar` timeout, and exact `SHA256SUMS` verification in `npm/redcode-cli`.

## v2.5.1

- Added `REDCODE_DISABLE_FREE_MODELS`, `REDCODE_CLAUDE_PATH`, `REDCODE_LOG_LEVEL`, `REDCODE_PRINT_LOGS`, `metadata.redcode/autoinvoke`, `x-redcode-directory`, and `redcode:///` URI support.

## v2.5.0 – v2.4.18

- GitHub Releases `/update` workflow with checksum verification, Question & file-conflict fixes, Obsidian TUI with default `chat` agent, WebSearch Hindi/Hinglish repair, and full intelligence/verification tool suite.
