# Configuration

RedCode uses JSON or JSONC configuration files with live reload on save.

```jsonc
{
  "$schema": "https://redcode-docs.netlify.app/schema/config.json",
  "default_agent": "chat",
  "permissions": {
    "external_directory": "ask"
  }
}
```

## Config File Locations

1. **Global config:** `~/.config/redcode/redcode.json` or `~/.config/redcode/redcode.jsonc`
2. **Project config:** `redcode.json(c)` or `.redcode/redcode.json(c)` (discovered from root to active directory)
3. **CLI/TUI config:** `~/.config/redcode/cli.json` (override inline via `REDCODE_CLI_CONFIG_CONTENT`)

## Common Keys

| Key | Description |
|---|---|
| `model` | Default model (`providerID/modelID` or `#variant`) |
| `default_agent` | Default primary agent (`chat`, `plan`, or `build`) |
| `permissions` | Tool and `external_directory` permission policies |
| `agents` | Custom agents and per-agent overrides |
| `commands` | Custom slash commands |
| `plugins` | Server and TUI plugins |
| `providers` | Built-in provider settings and custom OpenAI-compatible gateways (`discovery: true`) |
| `mcp` | Local and remote MCP servers (`mcp.servers`) |
| `skills` | Skill search paths and settings |
| `instructions` | Extra instruction files |
| `experimental.subagent_depth` | Maximum subagent nesting depth (default `2`) |

> [!TIP]
> RedCode watches config files and reloads agents, commands, skills, MCP servers, and plugins on save. Use `/reload` to force a full reload without restarting the server.

## Environment Variables

- `REDCODE_CONFIG_DIR` — Override config directory.
- `REDCODE_WORKSPACE_DIR` — Override default workspace directory (`~/redcode-workspace`).
- `REDCODE_PASSWORD` — Set authentication password for the HTTP server.
- `REDCODE_LOG_LEVEL` — Set log level (`DEBUG`, `INFO`, `WARN`, `ERROR`).
- `REDCODE_PRINT_LOGS` — Print logs to stderr.
- `REDCODE_DISABLE_FREE_MODELS` — Hide bundled free models from pickers.
- `REDCODE_CLAUDE_PATH` — Override Claude CLI executable path.
