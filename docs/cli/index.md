# CLI Overview

Run `redcode` to open the Obsidian Terminal UI, `redcode serve` for the HTTP server + Web UI on port `4444`, or `redcode --standalone` for an isolated private server.

## Common Commands

```sh
redcode                          # Launch TUI in ~/redcode-workspace (or current dir)
redcode serve                    # Start HTTP server & Web UI on port 4444
redcode service status           # Check shared background service
redcode service restart          # Restart unhealthy background service
redcode mcp add <name> --global --url <url>
redcode mcp list
redcode api get /api/info
redcode --standalone             # Private isolated server
```
