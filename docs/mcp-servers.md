# MCP Servers

Configure local or remote MCP servers under `mcp.servers` in `redcode.json(c)`.

```sh
redcode mcp add <name> --global --url <remote-url>
redcode mcp list
```

- Remote servers use OAuth by default; authenticate interactively via `/mcps`.
- For header-based authentication, reference `{env:MCP_API_KEY}` instead of hardcoding secrets.
- MCP resources are accessible via `list_mcp_resources` and `read_mcp_resource` (or Code Mode `execute`).
- Optional MCP presets ship disabled by default until explicitly enabled.
