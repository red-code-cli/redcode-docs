---
title: "Hermes"
description: "Use Console and Go models from Hermes Agent."
---

[Hermes Agent](https://hermes-agent.nousresearch.com) includes Redcode providers for pay-as-you-go and Go. It picks the
right API for each paid or Go model. Free-tier chat models require Redcode and return HTTP `403` from Hermes.

<Callout>
  The [Console CLI](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/harnesses/index.md#console-cli) sets up Hermes with one command, including the workspace's policies,
  MCP servers, skills and instructions. Run `npx @opencode/console setup hermes`. The steps below set it up by hand.
</Callout>

| Provider       | Plan          | Key variable           |
| -------------- | ------------- | ---------------------- |
| `opencode-zen` | Pay-as-you-go | `OPENCODE_ZEN_API_KEY` |
| `opencode-go`  | Go            | `OPENCODE_GO_API_KEY`  |

## Configure

Run the model setup and select **Redcode Zen** for pay-as-you-go or **Redcode Go** for Go.

```bash
hermes model
```

Paste a [personal API key](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/harnesses/index.md#get-an-api-key), then choose a model. Hermes saves the
key to `~/.hermes/.env` and the selection to `~/.hermes/config.yaml`.

```yaml title="~/.hermes/config.yaml"
model:
  provider: opencode-go
  default: kimi-k3
```

<Callout>Go requires a session ID on every request. Hermes v0.21.6 and later send it automatically.</Callout>

## Models

Use model IDs from the [Console](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/models.md#endpoints) or [Go](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/go.md#endpoints) table without a prefix.
Switch models in a session with `/model`, or pick one for a single run.

```bash
hermes chat --provider opencode-zen --model claude-sonnet-5-5
```

## Console MCP

Add the [Console MCP](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/harnesses/index.md#console-mcp) server with OAuth, then sign in from the browser.

```bash
hermes mcp add opencode-console --url https://opencode.ai/console/mcp --auth oauth
hermes mcp login opencode-console
```

Or add it to `~/.hermes/config.yaml` and run `/reload-mcp` in a session.

```yaml title="~/.hermes/config.yaml"
mcp_servers:
  opencode-console:
    url: https://opencode.ai/console/mcp
    auth: oauth
```
