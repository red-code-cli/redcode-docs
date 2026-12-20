# RedCode Docs

Official documentation for **RedCode CLI** (`redcode`, `v2.5.0`) — a terminal and web coding agent for Linux ARM64 (`glibc` and `musl`).

| Setting | Default |
| --- | --- |
| Executable | `redcode` |
| Default primary agent | `chat` (`websearch`-only; switch to `build` or `plan` for code editing) |
| Default Web UI port | `4444` (`http://127.0.0.1:4444`) |
| Default workspace | `~/redcode-workspace` (override: `REDCODE_WORKSPACE_DIR`) |
| Global config | `~/.config/redcode/redcode.json(c)` (override: `REDCODE_CONFIG_DIR`) |
| Project config | `.redcode/` |
| Data directory | `~/.local/share/redcode` (database: `redcode.db`, override: `REDCODE_DB`) |

- Website: [redcode-docs.netlify.app](https://redcode-docs.netlify.app)
- JSON Schemas: [config.json](https://redcode-docs.netlify.app/schema/config.json) · [cli.json](https://redcode-docs.netlify.app/schema/cli.json) · [desktop-theme.json](https://redcode-docs.netlify.app/schema/desktop-theme.json)
- Product repository: [red-code-cli/redcodecli](https://github.com/red-code-cli/redcodecli)
- Latest release: [GitHub Releases](https://github.com/red-code-cli/redcodecli/releases/latest)
- Agent index (`llms.txt`): [docs/llms.txt](docs/llms.txt)
- Developer attribution: Roshan Hacker

## 30-Second Quickstart (Linux ARM64)

```bash
BASE="https://github.com/red-code-cli/redcodecli/releases/latest/download"
ARCHIVE="redcode-linux-arm64.tar.gz" # Use redcode-linux-arm64-musl.tar.gz on Alpine / musl

curl -fsSL -o SHA256SUMS "$BASE/SHA256SUMS"
curl -fsSL -o "$ARCHIVE" "$BASE/$ARCHIVE"
sha256sum -c SHA256SUMS --ignore-missing
mkdir -p "$HOME/.redcode/bin"
tar -xzf "$ARCHIVE" -C "$HOME/.redcode/bin" redcode
chmod +x "$HOME/.redcode/bin/redcode"
export PATH="$HOME/.redcode/bin:$PATH"
redcode --version
redcode run "Summarize the files in this folder"
```

On Alpine / `musl`, install `libstdc++` first (`apk add --no-cache libstdc++`). See the full [Quickstart](docs/quickstart.md) for connecting a provider and running Chat, Plan, and Build workflows.

## Documentation Map

### Getting Started

- [Introduction](docs/index.md) — overview, verified Linux ARM64 downloads, updating, and Web UI entry points
- [Quickstart](docs/quickstart.md) — 10-step setup from installation to first Build review
- [Platform Support](docs/platforms.md) — `glibc` vs `musl` targets, `SHA256SUMS`, self-updater, and unavailable targets
- [Migrate from V1](docs/migrate-v1.md) — migration guide for legacy V1 configuration and agents

### Configuration

- [Config](docs/config.md) — `redcode.json(c)` schema, merging, and environment variables
- [Workspaces](docs/workspaces.md) — `~/redcode-workspace`, `REDCODE_WORKSPACE_DIR`, `external_directory`, and edit locking
- [Permissions](docs/permissions.md) — `allow` / `ask` / `deny` rule ordering and wildcards
- [Providers](docs/providers.md) — built-in and custom OpenAI/Anthropic-compatible endpoints
- [Models](docs/models.md) — model selection, variants, and defaults
- [Instructions](docs/instructions.md) — `AGENTS.md` and layered instruction loading
- [References](docs/references.md) — named read-only external directories
- [Network](docs/network.md) — proxy, TLS, and outbound request configuration
- [Policies](docs/policies.md) — organizational controls and enforcement rules
- [Enterprise](docs/enterprise.md) — enterprise deployment guidance
- [Themes](docs/themes.md) — UI theme configuration
- [Formatters](docs/formatters.md) — automatic post-edit code formatting
- [Snapshots](docs/snapshots.md) — workspace snapshot behavior
- [Warming](docs/warming.md) — prompt cache warming
- [Compaction](docs/compaction.md) — session context compaction

### Using RedCode

- [CLI Introduction](docs/cli/index.md) — starting RedCode, `mini`, background service, paths, and uninstall
- [CLI Commands](docs/cli/commands.md) — complete CLI command and flag reference
- [Terminal UI (TUI)](docs/cli/tui.md) — everyday composer, session, model, and history workflows
- [Web UI](docs/cli/web.md) — serving on port `4444`, pairing links, and authentication
- [CLI Settings](docs/cli/config.md) — `cli.json` configuration options
- [Keybinds](docs/cli/keybinds.md) — keyboard shortcuts and leader key customization
- [CLI Plugins](docs/cli/plugins.md) — TUI-specific plugin setup
- [CLI Providers](docs/cli/providers.md) — connecting providers from the terminal
- [CLI Theme](docs/cli/theme.md) — terminal color themes
- [ACP](docs/cli/acp.md) — Agent Client Protocol server
- [Slash Commands](docs/commands.md) — 23 built-in `/` workflows and custom Markdown/JSON commands
- [Attachments](docs/attachments.md) — attaching files, images, and PDFs

### Agents, Tools, and Skills

- [Agents](docs/agents.md) — 14 visible built-in agents (`chat` default, `build`, `plan`, and 11 subagents), 3 hidden internal agents, and custom agents
- [Tools](docs/tools.md) — built-in file, shell, web, image, interaction, browser, and engineering tools
- [Skills](docs/skills.md) — 16 built-in skills, custom `SKILL.md` discovery, `metadata.opencode/autoinvoke`, and experimental MCP Skills
- [Web Search](docs/websearch.md) — search providers, failover, permissions, and disabling

### Integrations

- [MCP Servers](docs/mcp-servers.md) — local/remote MCP setup, 6 disabled-by-default presets, OAuth, and MCP Skills (`io.modelcontextprotocol/skills`)
- [Plugins](docs/plugins.md) — loading, configuring, and controlling RedCode plugins
- [Claude Agent](docs/claude-agent.md) — connecting a Claude Agent account

### Build & SDK

- [Build on RedCode](docs/build/index.md) — overview of programmatic extension options
- [JavaScript Client](docs/build/client/index.md) · [Effect Client](docs/build/client/effect.md)
- [SDK Overview](docs/build/sdk/index.md) · [Effect SDK](docs/build/sdk/effect.md) · [Cloudflare](docs/build/sdk/cloudflare.md)
- [Building Plugins](docs/build/plugins/index.md) · [Server Plugins](docs/build/plugins/server.md) · [CLI Plugins](docs/build/plugins/cli.md) · [GUI Plugins](docs/build/plugins/gui/index.md) · [Effect Plugins](docs/build/plugins/effect.md) · [Effect Plugin RPC](docs/build/plugins/effect/rpc.md) · [Plugin RPC](docs/build/plugins/rpc.md) · [Migrate Plugins from V1](docs/build/plugins/migrate-v1.md)

### Troubleshooting & Resources

- [Troubleshooting](docs/troubleshooting.md) — service health, logs, ARM64/glibc/musl, port `4444`, WebSearch, Question tool, workspace conflicts, and profiling
- [Contributing](CONTRIBUTING.md) — documentation conventions, terminology, and validation checklist

### HTTP API Reference

- [API Overview](docs/api.md)
- Core: [agent](docs/api/agent.md) · [automation](docs/api/automation.md) · [blob](docs/api/blob.md) · [command](docs/api/command.md) · [form](docs/api/form.md) · [generate](docs/api/generate.md) · [info](docs/api/info.md) · [location](docs/api/location.md) · [model](docs/api/model.md) · [permission](docs/api/permission.md) · [project](docs/api/project.md) · [provider](docs/api/provider.md) · [skill](docs/api/skill.md) · [vcs](docs/api/vcs.md) · [worktree](docs/api/worktree.md)
- Sessions: [index](docs/api/session/index.md) · [active](docs/api/session/active.md) · [agent](docs/api/session/agent.md) · [command](docs/api/session/command.md) · [compact](docs/api/session/compact.md) · [context](docs/api/session/context.md) · [diff](docs/api/session/diff.md) · [fork](docs/api/session/fork.md) · [form](docs/api/session/form.md) · [generate](docs/api/session/generate.md) · [inbox](docs/api/session/inbox.md) · [interrupt](docs/api/session/interrupt.md) · [message](docs/api/session/message.md) · [model](docs/api/session/model.md) · [permission](docs/api/session/permission.md) · [prompt](docs/api/session/prompt.md) · [synthetic](docs/api/session/synthetic.md) · [wait](docs/api/session/wait.md)

## Schemas

Editor validation schemas are hosted directly on RedCode Docs:

- `https://redcode-docs.netlify.app/schema/config.json`
- `https://redcode-docs.netlify.app/schema/cli.json`
- `https://redcode-docs.netlify.app/schema/desktop-theme.json`
