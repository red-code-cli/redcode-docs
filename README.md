# Redcode Docs

Documentation for **Redcode CLI** (`redcode`, `v2.5.0`, default port `4444`, config at `~/.config/redcode/redcode.json(c)`, project `.redcode/`, default workspace `~/redcode-workspace` or `REDCODE_WORKSPACE_DIR`).

- Agent index (`llms.txt`): https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/llms.txt
- Redcode CLI repo: https://github.com/red-code-cli/redcodecli
- Latest release: https://github.com/red-code-cli/redcodecli/releases/latest

## 30-Second Quickstart: Install → First Prompt (Linux ARM64)

```bash
BASE="https://github.com/red-code-cli/redcodecli/releases/latest/download"
curl -fsSL -o SHA256SUMS "$BASE/SHA256SUMS"
curl -fsSL -o redcode-linux-arm64.tar.gz "$BASE/redcode-linux-arm64.tar.gz"
sha256sum -c SHA256SUMS --ignore-missing
mkdir -p "$HOME/.redcode/bin"
tar -xzf redcode-linux-arm64.tar.gz -C "$HOME/.redcode/bin" redcode
chmod +x "$HOME/.redcode/bin/redcode"
export PATH="$HOME/.redcode/bin:$PATH"
redcode --version
redcode run "Summarize the files in this folder"
```

> **Updated in `v2.5.0`:** `/update` and `redcode upgrade` check `red-code-cli/redcodecli` GitHub Releases with `SHA256SUMS` verification, Question tool concurrent settlement + Hindi/Unicode input hardening, per-file locking across `write`/`edit`/`patch`/`refactor`/`test_mutate`/`download_image`, serialized `blackboard` file leases, and synced documentation (agent `name` frontmatter, consistent `metadata.opencode/autoinvoke`, accurate Code Mode namespaces, and experimental MCP Skills `io.modelcontextprotocol/skills`).

## Documentation Index

- [Agents](docs/agents.md)
- [Attachments](docs/attachments.md)
- [Effect client](docs/build/client/effect.md)
- [JavaScript](docs/build/client/index.md)
- [Build on Redcode](docs/build/index.md)
- [Building TUI plugins](docs/build/plugins/cli.md)
- [Effect plugin RPC](docs/build/plugins/effect/rpc.md)
- [Effect plugins](docs/build/plugins/effect.md)
- [GUI](docs/build/plugins/gui/index.md)
- [Building plugins](docs/build/plugins/index.md)
- [Migrate plugins from V1](docs/build/plugins/migrate-v1.md)
- [Plugin RPC](docs/build/plugins/rpc.md)
- [Server](docs/build/plugins/server.md)
- [Cloudflare](docs/build/sdk/cloudflare.md)
- [Effect SDK](docs/build/sdk/effect.md)
- [SDK overview](docs/build/sdk/index.md)
- [Claude Agent](docs/claude-agent.md)
- [ACP](docs/cli/acp.md)
- [CLI commands](docs/cli/commands.md)
- [Settings](docs/cli/config.md)
- [CLI intro](docs/cli/index.md)
- [Keybinds](docs/cli/keybinds.md)
- [CLI plugins](docs/cli/plugins.md)
- [CLI providers](docs/cli/providers.md)
- [CLI theme](docs/cli/theme.md)
- [TUI](docs/cli/tui.md)
- [Web](docs/cli/web.md)
- [Commands](docs/commands.md)
- [Compaction](docs/compaction.md)
- [Config](docs/config.md)
- [API Overview](docs/console/api/index.md)
- [Inference API](docs/console/api/inference.md)
- [Model list API](docs/console/api/models.md)
- [Providers API](docs/console/api/providers.md)
- [Usage export API](docs/console/api/usage-export.md)
- [Billing](docs/console/billing.md)
- [Budgets](docs/console/budgets.md)
- [Go](docs/console/go.md)
- [Claude Code](docs/console/harnesses/claude-code.md)
- [Codex](docs/console/harnesses/codex.md)
- [Hermes](docs/console/harnesses/hermes.md)
- [Harnesses](docs/console/harnesses/index.md)
- [OpenClaw](docs/console/harnesses/openclaw.md)
- [Pi](docs/console/harnesses/pi.md)
- [Raycast](docs/console/harnesses/raycast.md)
- [Console intro](docs/console/index.md)
- [Members](docs/console/members.md)
- [Console models](docs/console/models.md)
- [Console providers](docs/console/providers.md)
- [Directory sync](docs/console/scim.md)
- [SSO](docs/console/sso.md)
- [Console web search](docs/console/websearch.md)
- [Basics](docs/console/workspaces.md)
- [Enterprise](docs/enterprise.md)
- [Formatters](docs/formatters.md)
- [Intro](docs/index.md)
- [Instructions](docs/instructions.md)
- [MCP servers](docs/mcp-servers.md)
- [Migrate from V1](docs/migrate-v1.md)
- [Models](docs/models.md)
- [Network](docs/network.md)
- [Permissions](docs/permissions.md)
- [Plugins](docs/plugins.md)
- [Policies](docs/policies.md)
- [Providers](docs/providers.md)
- [References](docs/references.md)
- [Skills](docs/skills.md)
- [Snapshots](docs/snapshots.md)
- [Themes](docs/themes.md)
- [Tools](docs/tools.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Warming](docs/warming.md)
- [Web search](docs/websearch.md)
- [API: api/agent](docs/api/agent.md)
- [API: api/automation](docs/api/automation.md)
- [API: api/blob](docs/api/blob.md)
- [API: api/command](docs/api/command.md)
- [API: api/form](docs/api/form.md)
- [API: api/generate](docs/api/generate.md)
- [API: api/info](docs/api/info.md)
- [API: api/location](docs/api/location.md)
- [API: api/model](docs/api/model.md)
- [API: api/permission](docs/api/permission.md)
- [API: api/project](docs/api/project.md)
- [API: api/provider](docs/api/provider.md)
- [API: api/session/active](docs/api/session/active.md)
- [API: api/session/agent](docs/api/session/agent.md)
- [API: api/session/command](docs/api/session/command.md)
- [API: api/session/compact](docs/api/session/compact.md)
- [API: api/session/context](docs/api/session/context.md)
- [API: api/session/diff](docs/api/session/diff.md)
- [API: api/session/fork](docs/api/session/fork.md)
- [API: api/session/form](docs/api/session/form.md)
- [API: api/session/generate](docs/api/session/generate.md)
- [API: api/session/inbox](docs/api/session/inbox.md)
- [API: api/session/index](docs/api/session/index.md)
- [API: api/session/interrupt](docs/api/session/interrupt.md)
- [API: api/session/message](docs/api/session/message.md)
- [API: api/session/model](docs/api/session/model.md)
- [API: api/session/permission](docs/api/session/permission.md)
- [API: api/session/prompt](docs/api/session/prompt.md)
- [API: api/session/synthetic](docs/api/session/synthetic.md)
- [API: api/session/wait](docs/api/session/wait.md)
- [API: api/skill](docs/api/skill.md)
- [API: api/vcs](docs/api/vcs.md)
- [API: api/worktree](docs/api/worktree.md)
- [API: api](docs/api.md)
