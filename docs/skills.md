---
title: Skills
description: How RedCode CLI loads skills — the auto-invoked redcode documentation skill, project and global skill folders, plugin and MCP skills, and the autoinvoke metadata flag.
---

# Skills

Skills are instruction packs the agent loads on demand. RedCode deliberately ships **no hardcoded engineering skill packs** — sessions stay lean, and a skill only enters context when it is relevant.

## The built-in `redcode` skill

When you ask about RedCode itself — setup, config, server, plugins, tools, API, troubleshooting or changelog — RedCode automatically invokes `redcode.md`. That skill indexes the live docs at <https://redcode-docs.netlify.app/> and the machine-readable index at <https://redcode-docs.netlify.app/llms.txt>.

This is the one skill that auto-invokes out of the box, so answers about RedCode come from the current docs rather than from memory.

## Adding your own skills

| Scope | Location | Loaded for |
|---|---|---|
| Project | `.redcode/skills/<name>/SKILL.md` | That workspace only |
| Global | `~/.config/redcode/skills/<name>/SKILL.md` | Every session |

A skill is a folder with a `SKILL.md` entry point. Plugins and MCP servers can also contribute skills dynamically, so a team can distribute conventions without copying files around.

## Controlling auto-invocation

```yaml title="SKILL.md front matter"
metadata:
  redcode/autoinvoke: false
```

Set `metadata.redcode/autoinvoke: false` when a skill should be available but never loaded automatically. The agent can still call it through the `skill` tool.

> [!TIP]
> Keep skills short and specific. A skill that restates general programming knowledge costs context on every turn and rarely changes the outcome.

## Related

- [Slash Commands](/commands/) — the workflows that most often pair with skills.
- [Plugins](/plugins/) — shipping skills through a plugin.
- [Tools](/tools/) — the `skill` tool itself.
