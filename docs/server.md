---
title: Background Server
description: Manage the RedCode background server on port 4444 — start it, authenticate it with REDCODE_PASSWORD, run it in isolated mode, check health and read the API.
---

# Background Server

RedCode runs a **shared background HTTP server**. It is the single owner of sessions, configuration, plugins, permissions, tools and the embedded Web UI. The TUI is a client of that server, not a separate process doing its own thing.

## What the server owns

| Area | Responsibility |
|---|---|
| Sessions | Every conversation, its history and running jobs |
| Configuration | Global and project config, reloaded on save |
| Plugins and tools | Which tools and plugin code load for a session |
| Permissions | What a session may read, write or execute |
| Web UI | Served from the same process on the same port |

Because the state lives in the server, closing the TUI does not kill a running session, and the Web UI can pick up the same conversation.

## Start the server

```sh title="terminal"
redcode serve
```

| Setting | Value |
|---|---|
| Default port | `4444` |
| Web UI | `http://localhost:4444` |
| Authentication | `REDCODE_PASSWORD` |
| Isolated mode | `redcode serve --standalone` |

## Authentication

On localhost the server assumes you are the only user. The moment it is reachable from another machine — a LAN address, a tunnel, a published container port — set a password.

```sh title="terminal"
export REDCODE_PASSWORD='a-long-random-value'
redcode serve
```

> [!CAUTION]
> Never expose an unauthenticated server. It can read and write your workspace and run shell commands. Without `REDCODE_PASSWORD`, anyone who can reach the port has the same access the agent does.

## Isolated mode

Pass `--standalone` to start a private single-process server instead of joining the shared service. Use it for a throwaway environment, a second server on one machine, or a session that must not interfere with your normal one.

```sh title="terminal"
redcode serve --standalone
```

## Manage the service

```sh title="terminal"
redcode service status
redcode service restart
```

Restart only when the service is stuck or unhealthy. Configuration edits reload automatically on save, and `/reload` forces a reload without dropping the process — a restart is the last resort, not the habit.

## Health and discovery

```sh title="terminal"
redcode api get /api/info
```

The OpenAPI description is served live at `/openapi.json`, so any HTTP client can explore the API without hand-written documentation. See [HTTP API](/build/api/).

## Troubleshooting

| Symptom | Check first |
|---|---|
| Web UI will not load | Is the service running (`redcode service status`), and is port `4444` reachable? |
| Requests rejected from another host | Set `REDCODE_PASSWORD` and retry with the password supplied |
| Config changes have no effect | Confirm you edited the file the server loads, then run `/reload` |
| Session vanished after closing the TUI | Was it started with `--standalone`? Isolated sessions do not appear in the shared service |
| Service will not restart cleanly | Read `~/.local/share/redcode/log/redcode.log` before retrying |

## Related

- [HTTP API](/build/api/) — the REST surface behind the server.
- [Troubleshooting](/troubleshooting/) — the full diagnostic order.
- [Web UI](/cli/web/) — the interface the server hosts.
