---
title: "Console intro"
description: "RedCode Console is an optional service that adds team workspaces, model inference, budgets, policies, and hosted web search."
---

> [!NOTE]
> The hosted Console web UI and API endpoints referenced in this section (`https://opencode.ai/console`, `https://opencode.ai/console/...`, and `https://opencode.ai/inference/...`) belong to the upstream OpenCode Console service rather than separately hosted `red-code-cli` infrastructure.

The [RedCode Console](https://opencode.ai/console) is an optional service that provides additional benefits to
using RedCode, on your own or as a team.

- [Workspaces](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/workspaces.md) for sharing access with your [team](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/members.md)
- [Inference](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/models.md) for both proprietary and open source models
- [Providers](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/providers.md) for connecting your own provider accounts through the Console gateway
- Usage tracking and [budget](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/budgets.md) controls
- Deploy team-wide policies to control RedCode behavior
- [Web search](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/websearch.md)
- [Harnesses](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/harnesses/index.md) for using Console models from Claude Code, Codex, and other agents
- [RedCode Go, Go Plus, and Go Teams](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/go.md), $10, $40, and $20/member monthly subscriptions for open source model access

## Get started

You don't need a team to use the Console. Every account starts with a **Personal** workspace where you are the only
member.

1. Sign in to the [Console](https://opencode.ai/console).
2. Subscribe to [Go](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/go.md), add [credits](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/billing.md#add-credits), or connect a [provider](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/providers.md).
3. Run `/connect` in RedCode and choose the workspace.
4. Optionally, [invite](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/members.md#invite-members) your team.

```text
/connect
```

## Policies

Providers and Tools rules from the Policies page apply to every RedCode client
connected to the workspace. They are delivered as [policy](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/policies.md#console)
statements that outrank the member's user and project configuration and take effect
within about a minute. Managed preferences and the system configuration file still
outrank the workspace; see [precedence](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/policies.md#precedence).
