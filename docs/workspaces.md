---
title: "Workspaces"
description: "How RedCode CLI resolves the active workspace, honors REDCODE_WORKSPACE_DIR, protects external paths, and coordinates concurrent edits."
---

RedCode scopes file discovery, editing, and shell execution to an active workspace directory.

## Default workspace

When started without a project directory, RedCode defaults to:

```text
~/redcode-workspace
```

Override this default with the `REDCODE_WORKSPACE_DIR` environment variable:

```bash
export REDCODE_WORKSPACE_DIR="$HOME/projects"
redcode
```

To open a specific project directly, pass its directory on the command line:

```bash
redcode ~/projects/my-app
```

Directories inside the same Git repository, including its worktrees, belong to the same project. A directory outside version control is treated as its own project.

## External directory protection

Paths outside the active project location, its Git worktree, or RedCode's configured workspace/runtime directories are checked against the `external_directory` permission action, which defaults to `ask`.

To inspect or customize access rules, configure `permissions` in `~/.config/redcode/redcode.json(c)` or `.redcode/redcode.json(c)`. See [Permissions](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/permissions.md) for rule order and wildcards.

To grant read access to specific outside directories by name without changing workspace location, use [References](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/references.md).

## Configuration and data paths

| Purpose | Default path | Override |
| --- | --- | --- |
| Global config | `~/.config/redcode/redcode.json(c)` | `REDCODE_CONFIG_DIR` |
| Project config | `.redcode/` | — |
| Persistent database | `~/.local/share/redcode/redcode.db` | `REDCODE_DB` |
| Logs | `~/.local/share/redcode/log/redcode.log` | — |
| Service registration | `~/.local/state/redcode/service.json` | — |
| Service config | `~/.config/redcode/service.json` | — |

Run `redcode debug paths` to print the exact resolved paths for your environment.

## File mutations and concurrent edits

When multiple tools or subagents operate in the same workspace:

- File mutations (`write`, `edit`, `patch`, `refactor`, `test_mutate`, and `download_image`) serialize per-path writes using internal file locks (`v2.4.33+`).
- Multi-agent workflows coordinate shared ownership with `blackboard` file leases, which validate canonical paths and enforce owner-checked release.
- Parallel subagents running independent implementations should use isolated Git worktrees (`opencode.worktree_create` in Code Mode or `/swarm`) so edits cannot collide before review and merge.

See [Troubleshooting](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/troubleshooting.md#workspace-file-conflicts) if you encounter concurrent write or lease conflicts.
