# HTTP API

RedCode serves a REST/JSON HTTP API on port `4444` (live OpenAPI specification at `/openapi.json`).

Use built-in tools (`tools.redcode.*` inside Code Mode) first; fall back to `redcode api` when needed:

```sh
redcode api get /api/info
redcode api post /api/session --data '{"title":"Example"}'
```

Inside Code Mode `fetch`, RedCode also accepts `redcode:///api/...` URIs.
