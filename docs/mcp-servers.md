---
title: MCP Servers
description: Add local or remote Model Context Protocol servers to RedCode CLI, authenticate them, and read MCP resources through tools or Code Mode.
---

# MCP Servers

RedCode is an MCP client. Servers are configured under `mcp.servers` in `redcode.json(c)`, and their tools and resources appear in the session alongside native ones.

## Add a server

```sh title="terminal"
redcode mcp add <name> --global --url <remote-url>
redcode mcp list
```

`--global` writes to your global config; omit it to keep the server scoped to the current project.

## Authentication

| Method | How |
|---|---|
| OAuth (default for remote) | Authenticate interactively via `/mcps` |
| Header-based | Reference `{env:MCP_API_KEY}` in the server config |

> [!WARNING]
> Never paste a token directly into `redcode.json(c)`. Use `{env:MCP_API_KEY}` so the secret stays in the environment and out of version control.

## Reading resources

| Tool | Use |
|---|---|
| `list_mcp_resources` | Browse what a server exposes |
| `read_mcp_resource` | Read one resource by URI |
| `execute` | Call the same operations from Code Mode |

MCP presets ship disabled until you enable them explicitly, so a fresh install never connects to a third-party server you did not choose.

## Related

- [Tools](/tools/) — native tools that sit beside MCP tools.
- [Plugins](/plugins/) — extending RedCode without an external server.
- [Permissions](/permissions/) — how external servers are trusted.
