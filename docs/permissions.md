---
title: Permissions & Security
description: RedCode CLI security defaults — external_directory prompts, chat-mode isolation, scoped cancellation, credential handling, release verification and responsible disclosure.
---

# Permissions & Security

RedCode CLI is **proprietary, closed-source software** developed by **Roshan Hacker**. All rights reserved. This page describes what the agent is allowed to do by default, and what you should change before using it on a real repository.

## Runtime security defaults

| Control | Default | Why it matters |
|---|---|---|
| `external_directory` | `"ask"` | Prompts before reading or modifying files outside the workspace |
| Chat mode isolation | `websearch` only | No workspace, shell, MCP, skill or subagent tools in `chat` |
| Scoped cancellation | Caller's own work only | `cancel` cannot reach another session's jobs |
| Release verification | `SHA256SUMS` on every download | Detects truncated or tampered binaries |
| Secret scanning | Available as `secret_scan` | Finds leaked credentials in your projects |

## The workspace boundary

By default the agent can act freely inside `~/redcode-workspace` and must ask before stepping outside it. That single boundary is what makes autonomous runs tolerable.

```jsonc title="redcode.jsonc"
{
  "permissions": {
    "external_directory": "ask"
  }
}
```

> [!WARNING]
> Setting `external_directory` to allow your entire home directory gives the agent access to SSH keys, cloud credentials and every other project on the machine. Scope the exception to one path instead.

## Credentials

- Reference secrets as `{env:VAR_NAME}` in `redcode.json(c)`; never paste a literal key.
- Never commit tokens, and never paste them into chat — transcripts are stored in `redcode.db`.
- Rotate any key that has appeared in a log, a screenshot or a public issue.
- Redact keys, tokens and headers before sharing logs or bug reports.

## Verifying a release

Both install routes verify checksums: `npm install -g redcode-cli` checks the archive, and `/update` verifies against `SHA256SUMS` before replacing the binary. If you install from a tarball by hand, run `sha256sum -c SHA256SUMS --ignore-missing` first — see [Platform Support](/platforms/).

## Reporting a vulnerability

Report security issues privately through the repository's security advisory form rather than a public issue. Include the version (`/status` or `redcode api get /api/info`), the mode in use, and a minimal reproduction. Do not include live credentials.

## Related

- [Workspaces](/workspaces/) — the directory model behind these defaults.
- [Agents & Modes](/agents/) — how mode restrictions are enforced.
- [Configuration](/config/) — where permission policies are set.
