# Server Plugins & Internal Registry

RedCode isolates its custom built-in plugins inside a single registry file:

`packages/core/src/plugin/redcode-plugins.ts`

```ts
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

To add any future internal RedCode feature (tool, slash command, session hook, or provider plugin), create the plugin module and add **one entry** to `RedcodePrePlugins` or `RedcodeProviderPlugins` — `internal.ts` loads both automatically with full `Requirements` typing and zero upstream merge clutter.

## Plugin Context APIs

- `ctx.tool.transform((editor) => editor.add({ ... }))` — Register native or Code Mode tools (`options: { namespace: "redcode.custom", codemode: true }`).
- `ctx.command.transform((editor) => editor.add({ name, description, execute: (input) => ... }))` — Register slash commands.
- `ctx.provider.transform((providers) => providers.models.update(providerID, id, (model) => ...))` — Register or enrich discovered models.
- `ctx.session.hook("context" | "compaction" | "generate", handler)` — Transform context/prompts cleanly.
- `ctx.session.synthetic({ sessionID, text })` — Post synthetic command output to a session.
- `ctx.event.subscribe({ types: [...] })` — React to runtime events (`model.updated`, `config.updated`).
