---
title: "Pi"
description: "Use Console and Go models from the Pi coding agent."
---

[Pi](https://pi.dev) includes Redcode providers for pay-as-you-go and Go. It picks the right API for each paid or Go
model. Free-tier chat models require Redcode and return HTTP `403` from Pi.

<Callout>
  The [Console CLI](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/harnesses/index.md#console-cli) sets up Pi with one command, including the workspace's policies, MCP
  servers, skills and instructions. Run `npx @opencode/console setup pi`. The steps below set it up by hand.
</Callout>

| Provider      | Plan          |
| ------------- | ------------- |
| `redcode`    | Pay-as-you-go |
| `opencode-go` | Go            |

## Configure

Both providers read the key from `OPENCODE_API_KEY`. Create a [personal API key](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/harnesses/index.md#get-an-api-key).

```bash
export OPENCODE_API_KEY="oc_sk_..."
pi --model opencode/claude-sonnet-5-5
```

You can also run `/login` in Pi and select the provider. Pi stores the key in `~/.pi/agent/auth.json`.

```text
/login opencode
```

## Go

Use the `opencode-go` provider with a key from a workspace with a [Go](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/go.md) subscription.

```bash
pi --model opencode-go/kimi-k3
```

## Models

Select a model as `<provider>/<model-id>`, using IDs from the [Console](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/models.md#endpoints) or
[Go](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/go.md#endpoints) table. List the models Pi knows about with `--list-models`.

```bash
pi --list-models opencode-go
```

Set a default in `~/.pi/agent/settings.json`, or press `Ctrl+S` in the `/model` picker.

```json title="~/.pi/agent/settings.json"
{
  "defaultProvider": "opencode-go",
  "defaultModel": "kimi-k3"
}
```

Run `pi update --models` when a new Console model doesn't appear yet.

## Console MCP

Pi v0.99.0 and later support MCP. Add the [Console MCP](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/harnesses/index.md#console-mcp) server, then sign in from the
browser.

```bash
pi mcp add opencode-console --url https://opencode.ai/console/mcp
pi mcp login opencode-console
```
