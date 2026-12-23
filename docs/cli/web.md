---
title: Web UI
description: The embedded RedCode Web UI on port 4444 — start it, open it, and how long replies, the composer and mention pills behave on touch devices.
---

# Web UI

The Web UI is the same session, rendered in a browser. It is served by the background server, so anything you started in the TUI is already there.

## Start it

```sh title="terminal"
redcode serve
```

Open `http://localhost:4444` (default port `4444`).

## Behaviour

| Behaviour | Detail |
|---|---|
| Long replies | Fold behind `Read more` / `Show less` |
| Composer focus | Tapping anywhere in the composer focuses the editor and opens the soft keyboard (`inputMode="text"`) |
| Mentions | `@` / `/` context pills and skill notices stay hidden in the transcript |
| Media | Image thumbnails and your own text remain visible |

> [!WARNING]
> The Web UI is unauthenticated on localhost by design. Before exposing port `4444` beyond your machine, set `REDCODE_PASSWORD` — see [Server](/server/#authentication).

## Related

- [Server](/server/) — authentication, isolated mode and health checks.
- [Terminal UI](/cli/tui/) — the terminal counterpart.
- [HTTP API](/build/api/) — the API the Web UI is built on.
