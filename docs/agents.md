---
title: Agents & Modes
description: RedCode CLI runs every request in chat, plan or build mode. Compare what each mode can touch, the eleven specialist subagents, and the subagent_depth setting.
---

# Agents & Modes

Every request in RedCode runs inside a **mode**. The mode decides what the agent is allowed to touch. When a task needs more than one line of work, the agent delegates to a specialist subagent instead of doing everything itself.

## Primary modes

| Mode | Purpose | Tool access |
|---|---|---|
| `chat` (default) | Conversation, explanations, research in English, Hindi or Hinglish | Optional `websearch` only; omitted for models without tool support |
| `plan` | Non-destructive investigation and step-by-step planning | Read, search and analysis tools, plus `question` |
| `build` | Full autonomous implementation and verification | Every authorised workspace, shell, MCP, skill and subagent tool |

The session opens in `chat`; switch from the composer.

## Choosing a mode

### Chat

Use it to understand something: read a file, explain an error, compare two approaches, draft a design. Chat cannot modify the workspace, which makes it the safe default for a first session in an unfamiliar repository.

### Plan

Use it when the change is real but you are not ready to make it. Plan mode reads, searches and reasons, then returns an ordered plan — and it can ask you questions rather than guess. Hand the plan to Build when you are satisfied.

### Build

Use it when you want the work done. Build has the full toolset: editing, patching, shell, verification, subagents and worktrees. Because it can write, review the plan first on anything you would not run unattended.

> [!NOTE]
> Mode is per request, not per install. Switching mode does not restart the session or lose context — a conversation can move from Chat to Plan to Build as the task grows.

## Specialist subagents

RedCode hands a bounded piece of work to a subagent and keeps the main conversation clean. Eleven specialists ship with `v2.6.0`:

| Subagent | Subagent | Subagent |
|---|---|---|
| `general` | `explore` | `architect` |
| `reviewer` | `debugger` | `tester` |
| `critic` | `swarm` | `strategist` |
| `tournament` | `coordinator` | |

The orchestrating agent picks a specialist based on the task and calls it through the `subagent` tool. Each runs with its own instructions and the caller's permissions — a subagent never gains access the parent session does not already have.

## Subagent nesting depth

From `v2.6.0` the default nesting depth is `2`: a child subagent may delegate one additional level before it must finish the work itself. Lower it for strictly flat delegation; raise it only if your provider budget and latency can absorb the extra calls.

```jsonc title="redcode.jsonc"
{
  "experimental": {
    "subagent_depth": 2
  }
}
```

## Related

- [Tools](/tools/) — what each mode can actually call.
- [Permissions](/permissions/) — how mode restrictions are enforced.
- [Slash Commands](/commands/) — workflows that run inside a mode.
