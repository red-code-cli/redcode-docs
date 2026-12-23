# Troubleshooting

1. **Check the shared service:**
   ```sh
   redcode service status
   redcode api get /api/info
   ```
2. **Isolate shared-service issues:**
   ```sh
   redcode --standalone
   ```
3. **Inspect logs:** `~/.local/share/redcode/log/redcode.log` (`role=cli` for client startup, `role=server` for sessions, providers, plugins, permissions, and tools).
4. **Verbose debug trace:**
   ```sh
   REDCODE_LOG_LEVEL=DEBUG redcode
   ```
5. **Do not** delete or edit `redcode.db` while diagnosing; back up persistent data first. Redact keys, tokens, and headers before sharing logs.
