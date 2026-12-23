# Permissions & Security

RedCode CLI is **proprietary, closed-source software** (developed by **Roshan Hacker**, all rights reserved).

## Runtime Security Defaults

- **`external_directory`:** defaults to `"ask"` — RedCode asks for confirmation before reading or modifying files outside the active workspace (`~/redcode-workspace`).
- **Chat mode isolation:** `chat` exposes optional `websearch` only (omitted for non-tool-capable models); workspace, shell, MCP, skill, and subagent tools stay disabled.
- **Scoped cancellation:** `cancel` stops only background jobs and direct child subagent trees owned by the calling session.
- **Credential safety:** Always reference API keys and tokens via `{env:VAR_NAME}` in `redcode.json(c)`. Never commit tokens, paste credentials in chat, or hardcode secrets in config or source files.
- **Release verification:** Always verify downloaded binaries against `SHA256SUMS` (handled automatically by both `npm install -g redcode-cli` and `/update`).
- **Security scanning:** Use `secret_scan` to detect leaked credentials and dependency vulnerabilities in your own projects.
- **Confidentiality:** Do not expose internal config paths, tokens, or proprietary implementation details in public bug reports or logs.
