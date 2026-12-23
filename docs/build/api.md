---
title: HTTP API
description: RedCode serves a REST/JSON API on port 4444 with a live OpenAPI document at /openapi.json, plus redcode:/// URIs inside Code Mode.
---

# HTTP API

RedCode serves a REST/JSON API on port `4444`. The OpenAPI description is live at `/openapi.json`, so any HTTP client or code generator can work against the running server rather than a stale spec.

## Calling the API

```sh title="terminal"
redcode api get /api/info
redcode api post /api/session --data '{"title":"Example"}'
```

Use the CLI wrapper first — it handles authentication and base URL for you.

## Prefer tools over raw HTTP

Inside a session, use the built-in tools (`tools.redcode.*` in Code Mode) before falling back to `redcode api`. Tools respect the active mode and permissions; raw HTTP calls do not benefit from either.

## URIs in Code Mode

Inside Code Mode `fetch`, RedCode accepts `redcode:///api/...` URIs:

```ts title="Code Mode"
const info = await fetch("redcode:///api/info");
```

## Authentication

When `REDCODE_PASSWORD` is set, requests must supply the password. Without it, the API is open to anyone who can reach port `4444` — see [Server](/server/#authentication).

## Related

- [Server](/server/) — ports, auth and isolated mode.
- [Tools](/tools/) — Code Mode and the tool namespace.
- [Web UI](/cli/web/) — the client that ships with the server.
