# Workspaces

RedCode isolates work inside a dedicated workspace directory by default:

- **Default path:** `~/redcode-workspace`
- **Override:** set `REDCODE_WORKSPACE_DIR=/path/to/workspace`
- **External access:** `external_directory` defaults to `"ask"`, so RedCode prompts before reading or modifying files outside the active workspace.
- **Media storage:** `download_image` saves verified assets cleanly inside `assets/images/...` within the workspace.

## Worktrees

RedCode exposes worktree management under the **`redcode`** Code Mode namespace (`redcode.worktree_create`, `redcode.worktree_list`, `redcode.worktree_remove`):
- Validates Git repositories and unborn `HEAD` clearly.
- Returns `[]` cleanly from `worktree_list` outside Git repositories.
- Guards concurrent operations with a per-project `KeyedMutex`.
