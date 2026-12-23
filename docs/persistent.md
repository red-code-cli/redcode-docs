---
title: Persistent Mode
description: Persistent Mode keeps RedCode CLI working until a goal is implemented and verified. Enable it with /persistent on or a #persistent model variant.
---

# Persistent Mode

Persistent Mode keeps RedCode focused on **completing and verifying** your goal before it stops. Without it, an agent may hand back a partial change and wait for you; with it, the agent keeps iterating until the work is actually done.

## Activate

### Slash command

```text title="RedCode CLI"
/persistent on
/persistent off
/persistent status
```

Running `/persistent` with no argument toggles the current state.

### Model variant

Select a model with the `#persistent` variant, for example `provider/model#persistent`. The mode then applies to every turn in that session.

## Behaviour

- Injects a concise `<persistent_mode>` system instruction across the `context` and `compaction` hooks while active.
- Skips `chat` mode, so ordinary conversation stays lean.
- Respects explicit stop requests, scope limits and permissions — it never invents busywork to look productive.

> [!TIP]
> Persistent Mode is most useful in `build` mode on a task with a clear definition of done, such as "make the test suite pass" or "remove every deprecated API call".

## Related

- [Slash Commands](/commands/) — the full command set.
- [Agents & Modes](/agents/) — how `build` mode differs from `plan`.
- [Changelog](/changelog/) — where Persistent Mode was introduced.
