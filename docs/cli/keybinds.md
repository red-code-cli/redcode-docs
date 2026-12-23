---
title: Keybinds
description: Configure RedCode CLI terminal shortcuts in ~/.config/redcode/cli.json — leader key, timeout, value formats and how to disable a binding.
---

# Keybinds

Terminal shortcuts are configured under `keybinds` in `~/.config/redcode/cli.json`.

## Keys

| Key | Purpose |
|---|---|
| `keybinds.leader` | The leader key for sequences |
| `leader.timeout` | How long the leader sequence waits for the next key |

## Value formats

A binding accepts a string, an array of strings, or an object:

```jsonc title="~/.config/redcode/cli.json"
{
  "keybinds": {
    "leader": "space",
    "leader": { "key": "space", "preventDefault": true }
  }
}
```

Use the object form when the terminal would otherwise act on the key first — `preventDefault` stops the terminal from consuming it.

## Disable a binding

Set it to `"none"` or `false`. Both mean "do nothing"; use whichever reads better in your config.

> [!TIP]
> Change the leader key if you use `space` as a word separator in another terminal tool — a conflicting leader makes every sequence feel unreliable.

## Related

- [CLI Settings](/cli/config/) — the file these keys live in.
- [Terminal UI](/cli/tui/) — the interface they drive.
