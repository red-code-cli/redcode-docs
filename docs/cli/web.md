---
title: "Web UI"
description: "Run RedCode in the browser on default port 4444, pair with one-time links, and authenticate standalone servers."
---

RedCode ships with a browser-based Web UI served from the same server that powers the Terminal UI. It is enabled by default and password-protected.

## Access

```bash
redcode pair
```

Example output structure:

```text
Open a link to connect. Links work once and expire in 5 minutes.

http://127.0.0.1:4444/auth/connect/...
```

Opening the link in a browser signs it in with a session cookie and loads the Web UI. Sessions last 30 days; changing the server password signs out existing sessions.

### Over SSH

When the server listens only on localhost, forward port `4444` from your machine and open the printed link locally:

```bash
ssh -L 4444:127.0.0.1:4444 my-server
```

RedCode defaults to port **`4444`** across all release channels so it does not collide with an upstream OpenCode server. Print the active address with:

```bash
redcode service status
```

### Remote access

To connect over the internet, pair through an [OpenTunnel](https://github.com/anomalyco/opentunnel) remote address:

```bash
redcode pair --remote
```

The first time `--remote` enables remote access, it prompts for confirmation because it exposes the server to the internet. In non-interactive terminals, pass `--yes` (`-y`) to confirm explicitly.

## Configure the background service

Change service options with `redcode service set`:

```bash
# Listen on every network interface
redcode service set hostname 0.0.0.0

# Use a custom port instead of 4444
redcode service set port 4444

# Replace the generated password
redcode service set password "a-long-secret"

# Allow a web client served from another origin
redcode service set cors https://app.example.com,https://other.example.com

# Pass an environment variable to the server process
redcode service set env OPENCODE_LOG_LEVEL DEBUG
```

Changing a setting stops the background server. Start it again to apply the new configuration:

```bash
redcode service start
```

## Standalone server

`redcode serve` runs the server in the foreground instead of through the shared background service:

```bash
redcode serve --hostname 0.0.0.0 --port 4444
```

Use `redcode serve` when you want to:

- Run RedCode on a shared, always-on, or remote host and connect with `redcode --server <url>`.
- Control hostname, port, and CORS origins for a single process.
- Run under a supervisor such as systemd.
- Keep a dedicated server separate from the shared background service.

Connect a CLI client to a running server with `--server`:

```bash
redcode --server http://127.0.0.1:4444
```

### Authentication

Set `REDCODE_PASSWORD` to use a fixed password with `redcode serve` and `redcode --server`:

```bash
REDCODE_PASSWORD="a-long-secret" redcode serve --port 4444
REDCODE_PASSWORD="a-long-secret" redcode --server http://127.0.0.1:4444
```

Other HTTP clients use HTTP Basic authentication with username `redcode`:

```bash
curl -u redcode:a-long-secret http://127.0.0.1:4444/api/info
```

`redcode service set password` applies only to the managed background service. `redcode serve` reads `REDCODE_PASSWORD` and otherwise generates a new password on each start.

### Containers

RedCode CLI does **not** currently publish an official Docker container image under `ghcr.io/anomalyco/opencode` (that registry hosts upstream OpenCode images).

If you build your own Linux ARM64 container around the standalone `redcode` binary:

- Pass `serve --hostname 0.0.0.0 --port 4444` so the server is reachable outside the container.
- Set `REDCODE_PASSWORD` so the password remains stable across restarts.
- Persist `~/.local/share/redcode` (session database) and `~/.config/redcode` (global configuration).
- Check readiness against `http://127.0.0.1:4444/api/info` with HTTP Basic auth (`-u redcode:<password>`).
