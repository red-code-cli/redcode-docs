---
title: Workspaces
description: How RedCode CLI isolates work inside ~/redcode-workspace, how external_directory permissions work, and how worktrees are created, listed and removed.
---

# Workspaces

RedCode keeps work inside one directory. The agent can read, write and run commands there without asking; anything outside it needs permission. That boundary is what makes `build` mode safe to leave running.

## Defaults

| Setting | Value |
|---|---|
| Default workspace | `~/redcode-workspace` |
| Override | `REDCODE_WORKSPACE_DIR=/path/to/workspace` |
| External access | `external_directory` defaults to `"ask"` |
| Media storage | `download_image` writes to `assets/images/...` inside the workspace |

Start RedCode with an explicit project directory when you do not want the default workspace:

```sh title="terminal"
redcode ~/code/my-project
```

## The external directory boundary

`external_directory: "ask"` means RedCode stops and asks before reading or modifying anything outside the active workspace. The options are deliberate:

```jsonc title="redcode.jsonc"
{
  "permissions": {
    "external_directory": "ask"
  }
}
```

| Value | Behaviour |
|---|---|
| `"ask"` | Prompt before touching files outside the workspace (default) |
| Allow | No prompt — only do this for directories you fully trust |
| Deny | Never touch anything outside the workspace |

> [!WARNING]
> Loosening `external_directory` for a whole home directory means the agent can modify SSH keys, credentials and other projects. Scope it to a project path instead.

## Worktrees

Worktree management lives in the `redcode` Code Mode namespace:

| Tool | What it does |
|---|---|
| `redcode.worktree_create` | Create an isolated worktree for a task |
| `redcode.worktree_list` | List worktrees for the project |
| `redcode.worktree_remove` | Remove a worktree |

The implementation is defensive by design:

- Validates that the directory is a Git repository and reports unborn `HEAD` clearly instead of failing obscurely.
- Returns `[]` from `worktree_list` outside a Git repository rather than throwing.
- Guards concurrent operations with a per-project `KeyedMutex`, so two agents cannot create the same worktree at once.

## Related

- [Permissions](/permissions/) — the full security model.
- [Tools](/tools/) — worktree tools and Code Mode.
- [Server](/server/) — where sessions and workspaces are owned.
