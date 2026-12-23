---
title: CLI Overview
description: The redcode command surface — launch the TUI, start the server, manage the service, add MCP servers and call the HTTP API from the shell.
---

# CLI Overview

The `redcode` binary has one job per invocation: open the TUI, start the server, manage the background service, or talk to the API. Nothing else.

## Common commands

```sh title="terminal"
redcode                          # Launch the TUI in ~/redcode-workspace (or the current directory)
redcode serve                    # Start the HTTP server and Web UI on port 4444
redcode service status           # Check the shared background service
redcode service restart          # Restart an unhealthy background service
redcode mcp add <name> --global --url <url>
redcode mcp list
redcode api get /api/info
redcode --standalone             # Private, isolated single-process server
```

## Command groups

| Group | Commands | Documentation |
|---|---|---|
| Session | `redcode`, `redcode <dir>` | [Terminal UI](/cli/tui/) |
| Server | `serve`, `--standalone`, `service` | [Server](/server/) |
| Interface | Web UI on `4444` | [Web UI](/cli/web/) |
| MCP | `mcp add`, `mcp list` | [MCP Servers](/mcp-servers/) |
| API | `api get`, `api post` | [HTTP API](/build/api/) |
| Settings | `cli.json`, `REDCODE_CLI_CONFIG_CONTENT` | [CLI Settings](/cli/config/) |

## Exit codes

| Code | Meaning |
|---|---|
| `0` | Success |
| Non-zero | The command failed — the message on stderr names the cause |

## Related

- [CLI Settings](/cli/config/) — preferences file and overrides.
- [Keybinds](/cli/keybinds/) — terminal shortcuts.
- [Troubleshooting](/troubleshooting/) — when a command does not behave.
