# Skills

RedCode keeps sessions lean by loading **no hardcoded engineering skill packs** by default.

## Built-in `redcode` Docs Skill

When you ask about RedCode itself (setup, config, server, plugins, tools, API, troubleshooting, or changelog), RedCode automatically invokes `redcode.md` (which indexes <https://redcode-docs.netlify.app/> and <https://redcode-docs.netlify.app/llms.txt>).

## Custom, Plugin & MCP Skills

- Add project skills in `.redcode/skills/<name>/SKILL.md`.
- Add global skills in `~/.config/redcode/skills/<name>/SKILL.md`.
- Connect MCP servers or plugins that expose skills dynamically.
- Control automatic invocation in frontmatter with `metadata.redcode/autoinvoke: false`.
