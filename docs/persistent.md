# Persistent Mode

**Persistent Mode** keeps RedCode focused on completing and verifying the user's goal before stopping.

## Activate

1. **Slash command (any model):**
   ```text
   /persistent on
   /persistent off
   /persistent status
   ```
   Running `/persistent` with no argument toggles it.
2. **Model variant:** select a model with `#persistent` variant (for example `provider/model#persistent`).

## Behavior

- Injects a concise `<persistent_mode>` system instruction across `context` and `compaction` hooks while active.
- Skips `chat` mode so ordinary conversation stays lean.
- Respects explicit stop requests, scope limits, and permissions — never invents busywork.
