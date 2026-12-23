---
title: Troubleshooting
description: Diagnose RedCode CLI problems in order — check the shared service, isolate with --standalone, read the logs, raise the log level, and know what not to touch.
---

# Troubleshooting

Work through these steps in order. Most RedCode problems are either "the shared service is unhealthy" or "the config file did not parse", and the first two commands separate those cases.

## 1. Check the shared service

```sh title="terminal"
redcode service status
redcode api get /api/info
```

If `status` is unhealthy or `api` does not answer, the problem is the service, not your session.

## 2. Isolate the problem

```sh title="terminal"
redcode --standalone
```

A private single-process server bypasses the shared service entirely. If the problem disappears here, the shared service is at fault; if it persists, it is the binary, the config or the provider.

## 3. Read the log

`~/.local/share/redcode/log/redcode.log`

| Role | Covers |
|---|---|
| `role=cli` | Client startup and argument handling |
| `role=server` | Sessions, providers, plugins, permissions, tools |

## 4. Raise the log level

```sh title="terminal"
REDCODE_LOG_LEVEL=DEBUG redcode
```

`DEBUG` is verbose by design — reproduce the problem once, then go back to `INFO`.

## 5. Common causes

| Symptom | Likely cause |
|---|---|
| `redcode: command not found` | Binary not on `PATH` — see [Platform Support](/platforms/) |
| Server starts, Web UI blank | Port `4444` already taken, or an old server still bound to it |
| Config ignored | Wrong file location, or JSON syntax error — check [Configuration](/config/) |
| Model errors from the provider | Gateway unreachable, wrong key, or a model the gateway does not expose |
| Session lost after closing the TUI | It was a `--standalone` session |

> [!CAUTION]
> Do not delete or edit `redcode.db` while diagnosing. Back up persistent data first, and redact keys, tokens and headers before sharing logs in an issue.

## Related

- [Server](/server/) — service management in detail.
- [Configuration](/config/) — config locations and validation.
- [Platforms](/platforms/) — correct build for your libc.
