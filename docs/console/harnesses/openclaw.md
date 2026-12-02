---
title: "OpenClaw"
description: "Use Console and Go models from OpenClaw."
---

[OpenClaw](https://openclaw.ai) includes Redcode providers for pay-as-you-go and Go. It picks the right API for each
paid or Go model and sends a session ID with every Go request. Free-tier chat models require Redcode and return HTTP
`403` from OpenClaw.

<Callout>
  The [Console CLI](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/harnesses/index.md#console-cli) sets up OpenClaw with one command, including the workspace's
  policies, MCP servers, skills and instructions. Run `npx @opencode/console setup openclaw`, then `openclaw gateway
  restart`. The steps below set it up by hand.
</Callout>

| Provider      | Plan          | Model prefix      |
| ------------- | ------------- | ----------------- |
| `redcode`    | Pay-as-you-go | `opencode/...`    |
| `opencode-go` | Go            | `opencode-go/...` |

The Go provider ships with OpenClaw. The pay-as-you-go provider is a plugin; install it if `openclaw models list`
doesn't show it.

```bash
openclaw plugins install @openclaw/opencode-provider
```

## Sign in

Sign in from the browser instead of pasting a key. It needs OpenClaw 2026.11.7 or later.

```bash
openclaw models auth login --provider opencode-go --method oauth
```

Open the link OpenClaw prints, confirm the code in Console, and pick a workspace with a [Go](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/go.md) subscription.
OpenClaw keeps and refreshes the sign-in itself.

Each provider signs in separately. Sign in to `redcode` too for pay-as-you-go models.

```bash
openclaw models auth login --provider opencode --method oauth
```

You can also choose **Redcode Go (browser sign-in)** during `openclaw onboard`, with `/login` in chat, or from
**Settings › Models › Add account**.

## Use an API key

Both providers read the same key from `OPENCODE_API_KEY`. Create a [personal API key](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/harnesses/index.md#get-an-api-key)
and pass it to onboarding.

```bash
openclaw onboard --opencode-go-api-key "$OPENCODE_API_KEY"
```

Or set it in `~/.openclaw/openclaw.json`.

```json5 title="~/.openclaw/openclaw.json"
{
  env: { vars: { OPENCODE_API_KEY: "oc_sk_..." } },
  agents: { defaults: { model: { primary: "opencode-go/kimi-k3" } } },
}
```

A key from a workspace without Go still lists Go's models, but requests to them fail until the workspace subscribes.

## Models

Select a model as `<provider>/<model-id>`, using IDs from the [Console](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/models.md#endpoints) or
[Go](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/go.md#endpoints) table. OpenClaw reads the model list from Console, so new models appear without an update.

```bash
openclaw models list --provider opencode-go
```

Set the default model for your agents.

```bash
openclaw config set agents.defaults.model.primary "opencode-go/kimi-k3"
```

## Console MCP

Add the [Console MCP](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/harnesses/index.md#console-mcp) server with OAuth, then sign in from the browser while the Gateway
runs.

```bash
openclaw mcp set opencode-console '{"url":"https://opencode.ai/console/mcp","transport":"streamable-http","auth":"oauth"}'
openclaw mcp login opencode-console
```
