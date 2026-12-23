# Plugins

Extend RedCode using external plugins configured in `redcode.json(c)`:

```jsonc
{
  "plugins": [
    "./.redcode/plugins/my-plugin.ts"
  ]
}
```

Plugins reload automatically on save. For adding built-in RedCode plugins directly to the distribution, see [Server Plugins](/build/plugins/server/).
