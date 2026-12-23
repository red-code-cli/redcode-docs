---
title: Slash Commands
description: Reference for RedCode CLI slash commands — session control commands such as /persistent, /update, /reload and /goal, plus the engineering workflow command set.
---

# Slash Commands

Slash commands are shortcuts that run inside the current session. They work in both the TUI and the Web UI composer.

## Session and control

| Command | What it does |
|---|---|
| `/persistent [on\|off\|status]` | Toggle Persistent Mode — keeps working until the goal is verified (`v2.6.0`) |
| `/update` | Check GitHub Releases, verify `SHA256SUMS`, update RedCode CLI |
| `/reload` | Reload config, agents, commands, skills, MCP servers and plugins |
| `/goal` | Keep working toward a stated objective (`pause` / `resume` / `clear`) |

Running `/persistent` with no argument toggles it. See [Persistent Mode](/persistent/) for the behaviour it injects.

## Engineering workflows

| Command | Focus |
|---|---|
| `/init` | Initialise project context |
| `/review`, `/critic` | Review and critique a change |
| `/architect` | Design and structure |
| `/debug`, `/trace` | Debug and trace behaviour |
| `/test`, `/fuzz` | Testing and fuzzing |
| `/security`, `/pentest` | Security review |
| `/perf`, `/bench` | Performance work |
| `/swarm`, `/tot`, `/compete` | Multi-agent strategies |
| `/issue`, `/spec`, `/gate`, `/equiv` | Issue handling and change gates |
| `/graph`, `/eval`, `/handoff`, `/condense` | Analysis and context management |
| `/fetch-image` | Retrieve an image into the workspace |

> [!NOTE]
> Commands are expanded into instructions for the active agent — they are not separate binaries. A command that needs `build` mode will tell you so rather than silently failing.

## Related

- [Persistent Mode](/persistent/) — the `/persistent` command in detail.
- [Skills](/skills/) — where workflow instructions come from.
- [Configuration](/config/) — defining your own commands under the `commands` key.
