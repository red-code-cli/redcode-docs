# Providers & Gateway Discovery

RedCode supports major LLM providers (OpenAI, Anthropic, Google, OpenRouter, Azure, Bedrock, Vertex, Ollama, LM Studio, vLLM, and custom OpenAI/Anthropic-compatible endpoints).

## Automatic Gateway Discovery (`GatewayDiscoveryPlugin`)

Added in **`v2.6.0`**: set `"discovery": true` on any custom OpenAI-compatible provider with a `baseURL` to automatically fetch models from `${baseURL}/models` (10-second timeout, 5-minute cache, never overwrites user-defined models):

```jsonc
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
