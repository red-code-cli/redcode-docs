# Tools & Code Mode

## Core Tools

`read`, `write`, `edit`, `apply_patch`, `glob`, `grep`, `shell`, `webfetch`, `websearch`, `question`, `todowrite`, `skill`, `subagent`, `execute` (Code Mode), `download_image`, `generate_image`, `generate_video`, `list_mcp_resources`, `read_mcp_resource`.

## Added in `v2.6.0` (Zero Tool Collisions)

- **`cancel`** — Cancels running background jobs or direct child subagent trees owned by the calling session.
- **`classify`** — Fast calibrated `predicate`, `choice`, and `score` classifier (active when a decision model is available).
- **`redcode.session.create` & `redcode.session.prompt`** (`cross-session`) — Create independent sessions or deliver `steer`/`queue` prompts across sessions on local environments (respects `subagent_depth` and caller permissions; distinct from `redcode.session.rename` and `redcode.session.move`).
- **`redcode.repl`** (`CodeModeRepl`) — Bounded per-session JSON key-value store (`set`, `get`, `delete`, `keys`, `summary`, `clear`; 64 keys / 256 KiB per key / 2 MiB per session / 6h TTL).

## Existing Code Intelligence, Verification & Security Tools

- **Discovery & Analysis:** `repo_map`, `codebase_search`, `ast_search`, `lsp`, `dep_graph`, `repo_pack`, `git_intel`, `causal_trace`, `semantic_diff`, `db_intel` (read-only).
- **Change & Gates:** `refactor`, `smart_gate`, `spec_guard`, `equiv_check`, `test_mutate`, `perf_bench`, `verify_claims`.
- **Security:** `secret_scan`, `taint_trace`, `fuzz_probe`.
- **Multi-Agent & Context:** `blackboard`, `workflow_graph`, `handoff`, `agent_eval`, `context_guard`, `structured_contract`, `sdk_bridge`.

## Worktrees (`redcode` namespace)

`redcode.worktree_create`, `redcode.worktree_list`, `redcode.worktree_remove` (plus `search(...)` inside `execute` to discover connected MCP servers and plugins).
