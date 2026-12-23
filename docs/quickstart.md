---
title: Quickstart
description: Install RedCode CLI on Linux ARM64 with npm or the GitHub release tarball, update with /update, and start your first session in Chat, Plan or Build mode.
---

# Quickstart

Install **RedCode CLI** on Linux ARM64 (`glibc` or `musl`), verify the download, and launch your first session. The npm route is one command; the tarball route is for hosts without Node.js.

## Requirements

- **Linux on ARM64** (aarch64), with either `glibc` or `musl`.
- A terminal with 256-colour support for the TUI.
- **Node.js 18+** — only if you install through npm.
- Git, recommended so worktrees and history tools work.

Not sure which libc you have? See [Platform Support](/platforms/).

## Install RedCode CLI

### Option 1: npm

```sh title="terminal"
npm install -g redcode-cli
```

### Option 2: GitHub release tarball

Download `redcode-linux-arm64.tar.gz` (glibc) or `redcode-linux-arm64-musl.tar.gz` (musl) from [GitHub Releases](https://github.com/red-code-cli/redcodecli/releases/latest), then verify and install:

```sh title="terminal"
sha256sum -c SHA256SUMS --ignore-missing
tar -xzf redcode-linux-arm64.tar.gz
install -m 755 redcode ~/.local/bin/redcode
```

> [!WARNING]
> Verify `SHA256SUMS` before installing. The same checksum file is what `/update` verifies against later, so a mismatch now means a corrupted download, not a bad release.

## Update

Inside RedCode CLI, run:

```text title="RedCode CLI"
/update
```

The updater checks the `red-code-cli/redcodecli` GitHub Releases, verifies the archive against `SHA256SUMS`, and replaces the binary in place. No reinstall, no config loss.

## Start your first session

```sh title="terminal"
redcode
```

- Opens in `~/redcode-workspace` unless you pass a project directory or set `REDCODE_WORKSPACE_DIR`.
- Starts in **Chat** mode. Switch between **Chat**, **Plan** and **Build** from the composer mode selector.
- The session belongs to the background server, so closing the terminal does not kill it.

## Open the Web UI

```sh title="terminal"
redcode serve
```

Then open `http://localhost:4444`. The Web UI serves the same sessions as the TUI.

> [!IMPORTANT]
> If the server is reachable from another machine, set `REDCODE_PASSWORD` first. An unauthenticated server gives whoever can reach port `4444` the same access the agent has. See [Server](/server/#authentication).

## Verify the install

| Check | Command | Expected |
|---|---|---|
| Binary on PATH | `which redcode` | A path such as `~/.local/bin/redcode` |
| Service running | `redcode service status` | Shared service reported as running |
| Server responding | `redcode api get /api/info` | JSON describing the server |
| Web UI reachable | open `http://localhost:4444` | The RedCode Web UI |

## If the first run fails

1. Check the service: `redcode service status`.
2. Isolate the shared service: `redcode --standalone`.
3. Read the log: `~/.local/share/redcode/log/redcode.log`.
4. Get a verbose trace: `REDCODE_LOG_LEVEL=DEBUG redcode`.

The full decision tree is in [Troubleshooting](/troubleshooting/).

## Next steps

- [Agents & Modes](/agents/) — choose between Chat, Plan and Build.
- [Configuration](/config/) — set a default model and permissions.
- [Providers](/providers/) — connect a hosted API, a local runtime or your own gateway.
