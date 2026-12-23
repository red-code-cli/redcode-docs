# Background Server

RedCode runs a shared background HTTP server that owns sessions, configuration, plugins, permissions, tools, and the embedded Web UI.

## Start & Port

```sh
redcode serve
```

- **Default port:** `4444`
- **Authentication:** configure `REDCODE_PASSWORD` when binding beyond localhost.
- **Isolated mode:** pass `--standalone` to run a private single-process server instead of connecting to the shared service.

## Manage the Service

```sh
redcode service status
redcode service restart
```

Only restart the service when stuck or unhealthy — config edits reload automatically on save (or via `/reload`).

## Health & Discovery

```sh
redcode api get /api/info
```

The OpenAPI description is served live at `/openapi.json`.
