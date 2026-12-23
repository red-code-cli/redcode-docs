# Models & Prompt Adapters

Select models using `providerID/modelID` or `providerID/modelID#variant`.

## Prompt Routing (`OptimizePlugin`)

All system prompts are derived from OpenCode `v2.6.7`, branded as **RedCode (developed by Roshan Hacker)**, and isolated from `chat` mode:

| Model Match | Prompt Adapter | Mode |
|---|---|---|
| Baseline (all coding models) | `system.txt` | base |
| `gpt-6.3-astra` / `gpt-astra-latest` | `gpt-astra-6.3.txt` | override |
| `gpt-*-astra` | `gpt-astra.txt` | override |
| `gpt-6.2`, `gpt-latest`, `gpt-sol-latest`, `gpt-terra-latest` | `gpt-6.2.txt` | override |
| Other `gpt*` | `gpt.txt` | override |
| `claude*` | `anthropic.txt` | append |
| `trinity*` | `trinity.txt` | override |
| `muse-ember*` | `meta-ember.txt` | after-first-line |
| `muse*` | `meta.txt` | append |
| `kimi*` / `kimi` family | `kimi.txt` | append |
