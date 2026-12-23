---
title: Configuration
description: RedCode CLI configuration reference — config file locations, JSONC schema, common keys, environment variables and live reload behaviour.
---

# Configuration

RedCode reads JSON or JSONC configuration files and **reloads them on save**. There is no build step and no restart: edit a file, and agents, commands, skills, MCP servers and plugins are picked up again.

## Config file locations

RedCode merges configuration from three places, in this order:

| Priority | File | Scope |
|---|---|---|
| 1 | `~/.config/redcode/redcode.json` or `.jsonc` | Global, every project |
| 2 | `redcode.json(c)` or `.redcode/redcode.json(c)` | Project, discovered from the repo root down to the active directory |
| 3 | `~/.config/redcode/cli.json` | Terminal and TUI settings only |

Override the config directory entirely with `REDCODE_CONFIG_DIR`, or inject CLI settings inline with `REDCODE_CLI_CONFIG_CONTENT`.

## A minimal config

```jsonc title="redcode.jsonc"
{
  "$schema": "https://redcode-docs.netlify.app/schema/config.json",
  "default_agent": "chat",
  "permissions": {
    "external_directory": "ask"
  }
}
```

The `$schema` line is worth keeping: editors use it for completion and validation, so a typo is flagged before the server ever reads the file.

## Common keys

| Key | Type | What it does |
|---|---|---|
| `model` | string | Default model (`providerID/modelID` or `#variant`) |
| `default_agent` | string | Default primary agent: `chat`, `plan` or `build` |
| `permissions` | object | Tool and `external_directory` policies |
| `agents` | object | Custom agents and per-agent overrides |
| `commands` | object | Custom slash commands |
| `plugins` | array | Server and TUI plugin paths |
| `providers` | object | Built-in provider settings and custom gateways (`discovery: true`) |
| `mcp.servers` | object | Local and remote MCP servers |
| `skills` | object | Skill search paths and settings |
| `instructions` | array | Extra instruction files |
| `experimental.subagent_depth` | number | Maximum subagent nesting depth (default `2`) |

> [!TIP]
> RedCode watches config files and reloads agents, commands, skills, MCP servers and plugins on save. Use `/reload` to force a full reload without restarting the server.

## Environment variables

| Variable | Purpose |
|---|---|
| `REDCODE_CONFIG_DIR` | Override the config directory |
| `REDCODE_WORKSPACE_DIR` | Override the default workspace (`~/redcode-workspace`) |
| `REDCODE_PASSWORD` | Authentication password for the HTTP server |
| `REDCODE_LOG_LEVEL` | `DEBUG`, `INFO`, `WARN` or `ERROR` |
| `REDCODE_PRINT_LOGS` | Print logs to stderr |
| `REDCODE_DISABLE_FREE_MODELS` | Hide bundled free models from pickers |
| `REDCODE_CLAUDE_PATH` | Override the Claude CLI executable path |

## Validate a change

```sh title="terminal"
redcode api get /api/info
```

If the server answers, the config loaded. If it does not, the log at `~/.local/share/redcode/log/redcode.log` names the file and the line that failed to parse.

## Related

- [Workspaces](/workspaces/) — where files are allowed to live.
- [Permissions](/permissions/) — the security defaults behind `permissions`.
- [Models & Prompt Adapters](/models/) — the `model` key and prompt routing.
