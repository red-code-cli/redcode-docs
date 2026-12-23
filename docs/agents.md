# Agents & Modes

## Primary Modes

| Mode | Purpose | Tool Access |
|---|---|---|
| `chat` (default) | Conversation, explanations, research (English, Hindi, Hinglish) | Optional `websearch` only (omitted for non-tool models) |
| `plan` | Non-destructive investigation and step-by-step planning | Read/search/analysis + `question` |
| `build` | Full autonomous implementation and verification | All authorized workspace, shell, MCP, skill, and subagent tools |

## Specialist Subagents

`general`, `explore`, `architect`, `reviewer`, `debugger`, `tester`, `critic`, `swarm`, `strategist`, `tournament`, `coordinator`.

## Subagent Nesting Depth

Starting in **`v2.6.0`**, default subagent nesting depth is **`2`** (child subagents can delegate one additional level). Override via config:

```jsonc
{
  "experimental": {
    "subagent_depth": 2
  }
}
```
