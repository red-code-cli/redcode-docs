---
title: "Agents"
description: "Define reusable agents in Markdown or config, each with its own system prompt, model, permissions, and mode."
---

Create a Markdown file to add a reusable agent. This example adds a read-only reviewer that the main agent can launch for code reviews:

```md title=".redcode/agents/reviewer.md"
---
description: Reviews changes for correctness and regressions
mode: subagent
model: anthropic/claude-sonnet-5-5#high
permissions:
  - action: edit
    resource: "*"
    effect: deny
  - action: shell
    resource: "*"
    effect: deny
---

Review the current changes. List findings in severity order with file and line references.
```

Ask your primary agent to use it:

```text
Use the reviewer subagent to review my current changes.
```

An agent combines a system prompt, model preference, permissions, and display details into a named assistant profile.

## Locations

Save Markdown agents globally for all projects or inside a project:

```text
~/.config/redcode/agents/<name>.md
.redcode/agents/<name>.md
```

RedCode discovers project `.redcode` directories from the current directory to the filesystem root. A nested path becomes part of the agent ID:

```text
.redcode/agents/team/reviewer.md  →  team/reviewer
```

## Formats

### Markdown

Frontmatter accepts the same fields as an `agents` configuration entry, plus an optional `name` field that overrides the filename-derived agent ID. The Markdown body becomes the agent's `system` prompt:

```md title=".redcode/agents/explainer.md"
---
name: explainer
description: Explains code without changing it
mode: subagent
---

Explain the relevant code with short examples. Do not edit files.
```

V1 frontmatter fields are deprecated. See [Agent files](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/migrate-v1.md#agent-files) for how files that still use them are read.

### JSONC

Define agents under `agents` in any [RedCode configuration file](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/config.md):

```jsonc title="redcode.jsonc"
{
  "$schema": "https://redcode-docs.netlify.app/schema/config.json",
  "agents": {
    "reviewer": {
      "description": "Reviews current changes",
      "mode": "subagent",
      "system": "Report findings in severity order.",
      "permissions": [
        { "action": "edit", "resource": "*", "effect": "deny" },
      ],
    },
  },
}
```

## Selection

Set the primary agent used when a session has not selected one:

```jsonc title="redcode.jsonc"
{
  "$schema": "https://redcode-docs.netlify.app/schema/config.json",
  "default_agent": "writer",
  "agents": {
    "writer": { "mode": "primary" },
  },
}
```

The selected default must exist, be visible, and support primary use. Otherwise RedCode uses `chat` (the built-in default), then the first visible primary-capable agent. Changing this setting does not replace the agent stored on an existing session.

## Modes

Set `mode` according to where the agent should run:

```jsonc
{
  "agents": {
    "reviewer": { "mode": "subagent" },
  },
}
```

| Mode | Behavior |
| --- | --- |
| `primary` | Runs as the main agent for a session. This is the default for a new custom agent. |
| `subagent` | Runs only in a child session through the `subagent` tool. |
| `all` | Runs either as a primary agent or a subagent. |

Subagents run with fresh context in their own child sessions. They always run in
the background: the parent receives a report when a child goes idle, and again
after each later round of work. The parent agent's `subagent` permissions control
which agents it may launch; the child uses its own configured permissions.

```jsonc
{
  "agents": {
    "orchestrator": {
      "permissions": [
        { "action": "subagent", "resource": "*", "effect": "deny" },
        { "action": "subagent", "resource": "reviewer", "effect": "allow" },
      ],
    },
  },
}
```

## Built-in agents

RedCode registers **17 built-in agents**: **14 visible** (3 primary modes and 11 specialist subagents) plus **3 hidden** internal agents.

### Primary agents

| Agent | ID | Default | Access & purpose |
| --- | --- | --- | --- |
| **Chat** | `chat` | Yes | Conversational Q&A, research, and explanations. Restricted to `websearch` only (all file, shell, edit, MCP, skill, and subagent tools are denied). |
| **Build** | `build` | No | Full-capability engineering agent inside the active workspace. Includes `question` and configured tool permissions; `external_directory` defaults to `ask`. |
| **Plan** | `plan` | No | Read-only exploration and five-phase planning mode. Denies normal file edits (allows saving plans under `~/.redcode/plan` only when requested) and allows `question`. |

### Specialist subagents

| Agent | ID | Access & purpose |
| --- | --- | --- |
| **General** | `general` | General-purpose multi-step implementation worker. Denies `question` and nested `subagent` calls. |
| **Explore** | `explore` | Read-only codebase exploration with `shell`, `read`, `glob`, `grep`, `lsp`, `ast_search`, `codebase_search`, `dep_graph`, `repo_map`, `repo_pack`, `db_intel`, `git_intel`, `causal_trace`, `taint_trace`, `semantic_diff`, `verify_claims`, `blackboard`, `webfetch`, and `websearch`. |
| **Architect** | `architect` | Read-only system architecture analysis using dependency graphs, blast radius, and structured change plans. |
| **Reviewer** | `reviewer` | Read-only code and security reviewer using diffs (`git diff`/`status`/`log`), `lsp`, `dep_graph`, `taint_trace`, and `secret_scan`. |
| **Debugger** | `debugger` | Root-cause debugging specialist using logs, `lsp`, `ast_search`, `git_intel`, and `causal_trace`. |
| **Tester** | `tester` | Verification and regression-testing specialist following repository conventions. |
| **Critic** | `critic` | Read-only adversarial judge (`write`, `edit`, `question`, and `subagent` denied) running `test_mutate`, `perf_bench`, `semantic_diff`, and security checks. |
| **Swarm** | `swarm` | Parallel multi-agent orchestrator partitioning disjoint work across isolated Git worktrees and `blackboard` file leases. |
| **Strategist** | `strategist` | Read-only Tree-of-Thought planner evaluating competing architectural approaches. |
| **Tournament** | `tournament` | Best-of-N parallel solver coordinator running competing strategies in isolated worktrees and verifying the winner. |
| **Coordinator** | `coordinator` | Cross-framework workflow coordinator managing `workflow_graph`, `handoff`, `agent_eval`, `context_guard`, and `structured_contract`. |

### Hidden internal agents

`compaction`, `title`, and `summary` are hidden primary agents used for maintenance tasks (context compaction, session titles, and PR-style summaries) and cannot be selected directly.

Override a built-in by using the same ID:

```jsonc
{
  "agents": {
    "build": {
      "permissions": [
        { "action": "shell", "resource": "git push *", "effect": "ask" },
      ],
    },
  },
}
```

## Merging

Agent definitions merge in configuration order. Later scalar values replace earlier values, request maps merge by key, and permission rules append:

```jsonc
{
  "permissions": [
    { "action": "shell", "resource": "*", "effect": "ask" },
  ],
  "agents": {
    "build": {
      "permissions": [
        { "action": "shell", "resource": "git status", "effect": "allow" },
      ],
    },
  },
}
```

Global `permissions` apply before agent-specific rules, so later agent rules can refine them.

## Options

### Description

`description` explains the agent's purpose. Add it to subagents because RedCode shows it to the model choosing which agent to launch:

```yaml
description: Reviews database migrations for safety
```

### Mode

`mode` accepts `primary`, `subagent`, or `all`. When omitted on a new custom agent, it defaults to `primary`:

```yaml
mode: all
```

### Model

`model` uses `provider/model` with an optional `#variant`:

```yaml
model: anthropic/claude-sonnet-5-5#high
```

JSON configuration also accepts the expanded form:

```jsonc
{
  "agents": {
    "reviewer": {
      "model": {
        "providerID": "anthropic",
        "model": "claude-sonnet-5-5",
        "variant": "high",
      },
    },
  },
}
```

- A subagent uses its configured model, or inherits the parent session's model when none is configured.
- A session stores its selected model separately. Selecting a primary agent by ID does not change that model.

### System

`system` sets the agent's system prompt. A non-empty value replaces the provider's base prompt for that agent:

```jsonc
{
  "agents": {
    "reviewer": { "system": "Review only. Do not modify files." },
  },
}
```

Project instructions, skills, references, and other instruction sources are still added. In a Markdown agent, put this text in the document body instead of a `system` frontmatter field.

### Permissions

`permissions` is an ordered list of matching rules:

```jsonc
{
  "agents": {
    "reviewer": {
      "permissions": [
        { "action": "*", "resource": "*", "effect": "deny" },
        { "action": "read", "resource": "src/**", "effect": "allow" },
      ],
    },
  },
}
```

| Field | Meaning |
| --- | --- |
| `action` | Tool or permission action. Wildcards are supported. |
| `resource` | Path, command, agent ID, or other value matched by the action. Wildcards are supported. |
| `effect` | `allow`, `ask`, or `deny`. |

The last matching rule wins, so put broad rules before exceptions. Common actions include:

| Action | Covers |
| --- | --- |
| `shell` | Shell commands |
| `edit` | Edit, write, and patch tools |
| `subagent` | Child agents |
| `read`, `glob`, `grep` | Local discovery tools |
| `webfetch`, `websearch` | Web tools |
| `skill` | Skill loading |

For `read`, `edit`, and `external_directory` resources, RedCode expands `~` and `$HOME`:

```jsonc
{ "action": "read", "resource": "~/notes/**", "effect": "allow" }
```

Shell resources remain raw command text and do not expand those values.

### Steps

`steps` sets a positive maximum number of model steps:

```yaml
steps: 8
```

On the final step, RedCode removes tools and asks the model to summarize in text. New user input resets the allowance.

### Hidden

`hidden` removes an agent from normal listings, interactive discovery, and the subagent catalog:

```yaml
hidden: true
```

This controls visibility, not security. Use permissions to restrict behavior.

### Color

`color` sets the agent's UI color using a six-digit hex value:

```yaml
color: "#ff6b6b"
```

### Disabled

`disabled` removes a built-in or custom agent at that point in configuration loading:

```jsonc
{
  "agents": {
    "plan": { "disabled": true },
  },
}
```

### Request

`request` accepts per-agent header and JSON body overlays:

```jsonc
{
  "agents": {
    "reviewer": {
      "request": {
        "headers": { "x-agent": "reviewer" },
        "body": { "temperature": 0.1 },
      },
    },
  },
}
```

> [!WARNING]
> The V2 session runner preserves these values but does not yet send them with model requests. Configure active request
> settings on the provider, model, or model variant instead.

Do not use legacy top-level fields such as `temperature`, `top_p`, `prompt`, `permission`, `tools`, `disable`, or `maxSteps` in new V2 agent configuration.
