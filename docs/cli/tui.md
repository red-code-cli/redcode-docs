---
title: Terminal UI (TUI)
description: The RedCode Obsidian TUI — chat-first layout, collapsed long outputs, tap-to-focus composer and hidden mention badges.
---

# Terminal UI (TUI)

RedCode ships the **Obsidian TUI**, a terminal interface built around the composer rather than around menus.

## Behaviour

| Behaviour | Detail |
|---|---|
| Starting mode | `chat` by default |
| Long outputs | Collapsed above 12 lines or 900 characters — tap to expand (`▸ Show more` / `▾ Show less`) |
| Composer focus | Tapping anywhere in the prompt row focuses the textarea and opens the keyboard on mobile terminals |
| Mentions | `@` / `/` badge rows stay hidden inside user messages while full context reaches the model |

Collapsing is the change that matters most in practice: a long agent run stays readable, and you open only the part you need to check.

## Working in the TUI

1. Start with `redcode` — it opens in `~/redcode-workspace` unless you pass a directory.
2. Switch modes from the composer: Chat, Plan or Build.
3. Use `/` for commands and `@` for files and skills.
4. Press `Ctrl+P` for settings.

> [!TIP]
> Sessions belong to the background server, so you can close the terminal and reopen the same conversation from the [Web UI](/cli/web/) later.

## Related

- [Web UI](/cli/web/) — the browser interface to the same sessions.
- [Keybinds](/cli/keybinds/) — customise shortcuts.
- [Agents & Modes](/agents/) — what each mode does.
