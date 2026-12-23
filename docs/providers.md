---
title: Providers & Gateway Discovery
description: Connect OpenAI, Anthropic, Google, OpenRouter, Azure, Bedrock, Vertex, Ollama, LM Studio, vLLM or your own gateway to RedCode CLI, with automatic /models discovery.
---

# Providers & Gateway Discovery

RedCode talks to hosted APIs, local runtimes, and anything that speaks the OpenAI or Anthropic wire format. You choose the provider once in config; the agent picks the model per request.

## Supported providers

| Type | Providers |
|---|---|
| Hosted APIs | OpenAI, Anthropic, Google, OpenRouter, Azure, Bedrock, Vertex |
| Local runtimes | Ollama, LM Studio, vLLM |
| Custom | Any OpenAI- or Anthropic-compatible endpoint |

## Automatic gateway discovery

Added in `v2.6.0`. Set `"discovery": true` on any custom OpenAI-compatible provider with a `baseURL`, and RedCode fetches the model list from `${baseURL}/models` by itself:

```jsonc title="redcode.jsonc"
{
  "providers": {
    "my-gateway": {
      "discovery": true,
      "settings": {
        "baseURL": "https://gateway.example.com/v1",
        "apiKey": "{env:GATEWAY_API_KEY}",
        "headers": {
          "X-Team": "platform"
        }
      }
    }
  }
}
```

## How discovery behaves

| Behaviour | Detail |
|---|---|
| Endpoint | `${baseURL}/models` |
| Timeout | 10 seconds |
| Cache | 5 minutes |
| User-defined models | Never overwritten |

If the gateway is slow or down, discovery fails quietly and the models you defined by hand keep working. Nothing is removed from your configuration.

> [!WARNING]
> Keep keys out of the config file. Use `{env:VARIABLE_NAME}` — the value is read from the environment at load time and never written to disk.

## Connect your own gateway

1. Export the key:

   ```sh title="terminal"
   export GATEWAY_API_KEY=sk-...
   ```

2. Add the provider block to `~/.config/redcode/redcode.jsonc` for every project, or `.redcode/redcode.jsonc` for one.
3. Save. Configuration reloads automatically; run `/reload` if the model list still looks stale, or wait out the 5-minute cache.

## Related

- [Models & Prompt Adapters](/models/) — how a model maps to a prompt.
- [Configuration](/config/) — the `providers` key in context.
- [Permissions](/permissions/) — credential handling rules.
