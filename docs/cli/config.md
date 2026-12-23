---
title: CLI Settings
description: Terminal and TUI preferences for RedCode CLI live in ~/.config/redcode/cli.json, overridable inline with REDCODE_CLI_CONFIG_CONTENT.
---

# CLI Settings

Terminal and TUI preferences live in one file: `~/.config/redcode/cli.json` (or `$XDG_CONFIG_HOME/redcode/cli.json`). There is no project-local CLI config — these are your settings, not the repository's.

## Where settings live

| Setting | Location |
|---|---|
| CLI and TUI preferences | `~/.config/redcode/cli.json` |
| Inline override | `REDCODE_CLI_CONFIG_CONTENT` |
| Editable in the UI | `Ctrl+P` → **Open settings** |

Most settings are also editable from the TUI, which writes back to the same file.

## Override inline

```sh title="terminal"
REDCODE_CLI_CONFIG_CONTENT='{"theme":"dark"}' redcode
```

Useful for a one-off session, a shared machine, or a container where you cannot write to the home directory.

> [!NOTE]
> CLI settings are separate from `redcode.json(c)`. Agent, provider, permission and plugin configuration belongs in the [main config](/config/); colours, keybinds and terminal behaviour belong here.

## Related

- [Keybinds](/cli/keybinds/) — the `keybinds` block in this file.
- [Terminal UI](/cli/tui/) — what the settings change.
- [Configuration](/config/) — the server-side config.
