# RedCode CLI Documentation

**RedCode CLI** (`redcode`, `v2.6.0`, developed by **Roshan Hacker**) is a Linux ARM64 (`glibc` and `musl`) coding agent with an Obsidian Terminal UI (TUI), embedded Web UI, background server, native code intelligence tools, MCP support, and a clean internal plugin registry.

## Key Defaults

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

## Start Here

- [Quickstart](/quickstart/) — Install RedCode CLI and run your first prompt.
- [Changelog](/changelog/) — Full version history (`v2.6.0` down to `v2.4.18`).
- [Server](/server/) — Manage the shared background service on port `4444`.
- [Agents & Modes](/agents/) — `chat`, `plan`, `build`, specialist agents, and nesting depth `2`.
- [Tools](/tools/) — Native tools, `cancel`, `classify`, `redcode.session.*`, `redcode.repl`, and verification suites.
- [Providers & Gateway Discovery](/providers/) — Providers and automatic `/models` discovery.
- [Server Plugins](/build/plugins/server/) — Extend RedCode cleanly via `redcode-plugins.ts` or external plugins.
