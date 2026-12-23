---
title: Tools & Code Mode
description: Reference for every RedCode CLI tool — core file and shell tools, the v2.6.0 additions (cancel, classify, cross-session, repl), code intelligence, verification and security suites.
---

# Tools & Code Mode

Tools are what the agent calls to touch your machine. Availability depends on the active [mode](/agents/) and the permissions granted to the session.

## Core tools

| Tool | What it does |
|---|---|
| `read` / `write` | Read a file, or create and overwrite one |
| `edit` / `apply_patch` | Targeted edits and patch application |
| `glob` / `grep` | Find files by pattern, search file contents |
| `shell` | Run commands in the workspace |
| `webfetch` / `websearch` | Fetch a URL, or search the web |
| `question` | Ask you a blocking question instead of guessing |
| `todowrite` | Maintain the task list for the session |
| `skill` | Load a skill's instructions into context |
| `subagent` | Delegate a bounded task to a specialist |
| `execute` | Code Mode: run a program that calls tools |
| `download_image`, `generate_image`, `generate_video` | Media retrieval and generation |
| `list_mcp_resources`, `read_mcp_resource` | Browse and read connected MCP resources |

## Added in v2.6.0

Four tools landed in this release. All are namespaced, so they cannot collide with upstream names.

### cancel

`redcode.tool.cancel` stops background jobs and direct child subagent trees that belong to the calling session. It cannot reach another session's work.

### classify

A fast calibrated classifier with `predicate`, `choice` and `score` modes. It activates only when a decision model is available.

### cross-session

`redcode.session.create` and `redcode.session.prompt` create independent sessions and deliver `steer` or `queue` prompts to them on local environments. It respects `subagent_depth` and caller permissions, and is distinct from `redcode.session.rename` and `redcode.session.move`.

### redcode.repl

`CodeModeRepl` is a bounded, per-session JSON key-value store for Code Mode with `set`, `get`, `delete`, `keys`, `summary` and `clear`.

| Limit | Value |
|---|---|
| Keys per session | 64 |
| Value size | 256 KiB per key |
| Session size | 2 MiB |
| Time to live | 6 hours |

## Code intelligence, verification and security

### Discovery and analysis

`repo_map`, `codebase_search`, `ast_search`, `lsp`, `dep_graph`, `repo_pack`, `git_intel`, `causal_trace`, `semantic_diff`, and `db_intel` (read-only).

### Change and gates

`refactor`, `smart_gate`, `spec_guard`, `equiv_check`, `test_mutate`, `perf_bench`, `verify_claims`.

### Security

`secret_scan`, `taint_trace`, `fuzz_probe`.

### Multi-agent and context

`blackboard`, `workflow_graph`, `handoff`, `agent_eval`, `context_guard`, `structured_contract`, `sdk_bridge`.

## Worktrees

Worktree operations live in the `redcode` namespace: `redcode.worktree_create`, `redcode.worktree_list` and `redcode.worktree_remove`. Inside `execute`, `search(...)` discovers connected MCP servers and plugins.

> [!IMPORTANT]
> A tool being listed here does not mean it is available in your session. Chat exposes no workspace tools at all, Plan is read-only, and anything outside the authorised workspace is refused regardless of mode.

## Related

- [Agents & Modes](/agents/) — which tools each mode enables.
- [Permissions](/permissions/) — the policy layer behind tool access.
- [MCP Servers](/mcp-servers/) — where the MCP tools come from.
