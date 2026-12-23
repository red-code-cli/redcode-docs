# Permissions & Security

- **`external_directory`:** defaults to `"ask"` — RedCode requests approval before operating outside the active workspace.
- **Chat mode isolation:** `chat` exposes optional `websearch` only (omitted for non-tool models); workspace, shell, MCP, skill, and subagent tools stay disabled.
- **Scoped cancellation:** `cancel` only stops jobs and direct child subagents owned by the calling session.
- **Secrets handling:** use `{env:VAR_NAME}` in config instead of inline keys; run `secret_scan` to audit code and dependencies.
