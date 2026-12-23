---
title: Plugins
description: Extend RedCode CLI with external plugins loaded from redcode.json(c), and see how the built-in plugin registry works for internal features.
---

# Plugins

Plugins extend RedCode with your own tools, commands, hooks and providers. They load from configuration, so adding one never means rebuilding the CLI.

## External plugins

```jsonc title="redcode.jsonc"
{
  "plugins": [
    "./.redcode/plugins/my-plugin.ts"
  ]
}
```

Plugins reload automatically when you save the file — no restart, no lost session.

> [!NOTE]
> A plugin listed in the project config loads for that workspace only. Put it in the global config when you want it everywhere.

## Built-in plugins

Since `v2.6.0`, plugins that ship with RedCode are registered in one file at `packages/core/src/plugin/redcode-plugins.ts`. `RedcodePrePlugins` and `RedcodeProviderPlugins` are spread into `internal.ts`, so a new internal tool, command, hook or provider plugin needs one file and one registry line. The `redcode.*` prefixes keep internal tools from colliding with anything else.

See [Server Plugins](/build/plugins/server/) for the registry shape and the plugin context APIs.

## Related

- [Server Plugins](/build/plugins/server/) — the internal registry and context APIs.
- [Tools](/tools/) — how plugin tools surface in a session.
- [Skills](/skills/) — distributing instructions alongside code.
