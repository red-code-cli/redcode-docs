---
title: Models & Prompt Adapters
description: Select a model with providerID/modelID or a #variant, and see which system prompt adapter RedCode applies to each model family.
---

# Models & Prompt Adapters

A model reference has the shape `providerID/modelID`, optionally with a variant suffix:

```text
anthropic/claude-sonnet#persistent
openai/gpt-6.2
my-gateway/qwen-coder
```

## Prompt routing

System prompts are not one blob. RedCode ships external prompt files, branded as **RedCode (developed by Roshan Hacker)** and synced from OpenCode `v2.6.7`, and selects one per model family:

| Model match | Prompt file | Mode |
|---|---|---|
| Baseline (all coding models) | `system.txt` | base |
| `gpt-6.3-astra`, `gpt-astra-latest` | `gpt-astra-6.3.txt` | override |
| `gpt-*-astra` | `gpt-astra.txt` | override |
| `gpt-6.2`, `gpt-latest`, `gpt-sol-latest`, `gpt-terra-latest` | `gpt-6.2.txt` | override |
| Other `gpt*` | `gpt.txt` | override |
| `claude*` | `anthropic.txt` | append |
| `trinity*` | `trinity.txt` | override |
| `muse-ember*` | `meta-ember.txt` | after-first-line |
| `muse*` | `meta.txt` | append |
| `kimi*` | `kimi.txt` | append |

**Override** replaces the baseline prompt, **append** adds family-specific instructions to it, and **after-first-line** inserts after the opening line — each family gets the framing it responds to best.

> [!NOTE]
> `chat` mode is isolated from these adapters on purpose: a conversational turn should not inherit coding-agent instructions it does not need.

## Set a default model

```jsonc title="redcode.jsonc"
{
  "model": "anthropic/claude-sonnet"
}
```

## Variants

A `#variant` suffix switches behaviour for that session — for example `#persistent` enables [Persistent Mode](/persistent/) without touching config.

## Related

- [Providers](/providers/) — where the models come from.
- [Persistent Mode](/persistent/) — the `#persistent` variant.
- [Configuration](/config/) — the `model` key.
