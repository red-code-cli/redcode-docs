---
title: Server Plugins & Internal Registry
description: How RedCode registers built-in plugins in redcode-plugins.ts, and the plugin context APIs for tools, commands, providers, session hooks and events.
---

# Server Plugins & Internal Registry

Built-in RedCode features are plugins too. They live in a single registry file so that adding one is a one-line change rather than a merge conflict.

## The registry

`packages/core/src/plugin/redcode-plugins.ts`

```ts title="redcode-plugins.ts"
export const RedcodePrePlugins = [
  PersistentPlugin.Plugin,
  CancelTool.Plugin,
  ClassifyTool.Plugin,
  CrossSessionTools.Plugin,
  CodeModeRepl.Plugin,
] as const satisfies readonly InternalPlugin[]

export const RedcodeProviderPlugins = [
  GatewayDiscoveryPlugin.Plugin,
] as const satisfies readonly InternalPlugin[]
```

To add a future internal feature — a tool, a slash command, a session hook or a provider plugin — create the module and add **one entry** to `RedcodePrePlugins` or `RedcodeProviderPlugins`. `internal.ts` loads both automatically with full `Requirements` typing, and nothing upstream needs patching.

## Plugin context APIs

| API | Use |
|---|---|
| `ctx.tool.transform(...)` | Register native or Code Mode tools (`options: { namespace: "redcode.custom", codemode: true }`) |
| `ctx.command.transform(...)` | Register slash commands |
| `ctx.provider.transform(...)` | Register or enrich discovered models |
| `ctx.session.hook("context" \| "compaction" \| "generate", handler)` | Transform context and prompts |
| `ctx.session.synthetic({ sessionID, text })` | Post synthetic command output to a session |
| `ctx.event.subscribe({ types: [...] })` | React to runtime events such as `model.updated` and `config.updated` |

> [!NOTE]
> Namespacing is mandatory for internal tools (`redcode.*`). It is what keeps a shipped feature from colliding with a user plugin or an MCP server that happens to use the same name.

## Related

- [Plugins](/plugins/) — external plugins and reload behaviour.
- [Tools](/tools/) — where registered tools appear.
- [Changelog](/changelog/) — the release that introduced the registry.
