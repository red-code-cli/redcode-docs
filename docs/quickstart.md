---
title: "Quickstart"
description: "Install RedCode CLI on Linux ARM64, verify the release checksum, connect a provider, and run your first Chat, Plan, and Build workflow."
---

This guide takes you from a fresh Linux ARM64 machine to a verified installation and your first working session in RedCode CLI.

## 1. Check requirements

- **Architecture:** Linux ARM64 (`aarch64` / `arm64`). Check with `uname -m`.
- **C library:** `glibc` (Ubuntu, Debian, Termux proot) or `musl` (Alpine, minimal containers). Check with `ldd --version 2>&1 | head -n 1`.
- **Tools:** `curl`, `tar`, and `sha256sum`.
- **Alpine / `musl` only:** Install `libstdc++` before running `redcode`:

  ```bash
  apk add --no-cache libstdc++
  ```

- **Model access:** An API key or account for a supported model provider, or a custom OpenAI/Anthropic-compatible endpoint.

See [Platform support](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/platforms.md) for architecture and C-library details.

## 2. Install RedCode CLI

Download the standalone release archive and checksums from [GitHub Releases](https://github.com/red-code-cli/redcodecli/releases/latest):

```bash
BASE="https://github.com/red-code-cli/redcodecli/releases/latest/download"
ARCHIVE="redcode-linux-arm64.tar.gz" # Use redcode-linux-arm64-musl.tar.gz on Alpine / musl

curl -fsSL -o SHA256SUMS "$BASE/SHA256SUMS"
curl -fsSL -o "$ARCHIVE" "$BASE/$ARCHIVE"
```

## 3. Verify integrity and extract

Verify the downloaded archive against `SHA256SUMS` before extracting it:

```bash
sha256sum -c SHA256SUMS --ignore-missing
mkdir -p "$HOME/.redcode/bin"
tar -xzf "$ARCHIVE" -C "$HOME/.redcode/bin" redcode
chmod +x "$HOME/.redcode/bin/redcode"
export PATH="$HOME/.redcode/bin:$PATH"
```

Add `export PATH="$HOME/.redcode/bin:$PATH"` to your shell profile (`~/.bashrc`, `~/.zshrc`, or `~/.profile`) so `redcode` is available in new shells.

## 4. Confirm the binary works

```bash
redcode --version
redcode debug paths
```

`redcode debug paths` prints your active `config`, `data`, `state`, `cache`, `db`, and `log` directories without starting the background server.

## 5. Open a project directory

Move into the repository you want to work on:

```bash
cd ~/projects/my-app
```

When no project directory is specified, RedCode uses `~/redcode-workspace` as its default workspace (configurable via `REDCODE_WORKSPACE_DIR`). Access to paths outside the active workspace triggers an `external_directory` permission prompt. See [Workspaces](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/workspaces.md).

## 6. Start RedCode

Launch the full-screen terminal UI:

```bash
redcode
```

Other entry points:

- Minimal terminal UI: `redcode mini`
- Browser Web UI on default port `4444`: `redcode serve` (or `redcode pair` for a one-time pairing link)
- One-shot non-interactive prompt: `redcode run "Summarize this repository"`

## 7. Connect a model provider

Inside the TUI, run `/connect` to sign in or add a provider API key. You can also connect from the shell:

```bash
redcode auth login
redcode models
```

To configure custom OpenAI- or Anthropic-compatible endpoints, see [Providers](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/providers.md).

## 8. Ask a question in Chat mode (default)

New sessions start in **Chat** mode (`chat`), which is restricted to `websearch` when enabled and supported by the active model. Local file, shell, and editing tools are disabled in Chat mode.

```text
What are the main trade-offs between SQLite WAL mode and rollback journal mode?
```

If a task requires reading or modifying project files, switch agents with **Shift+Tab** or `/agents`.

## 9. Plan a change in Plan mode

Switch to **Plan** (`plan`) to explore the codebase without modifying project source files:

```text
Plan how to add request timeouts to the HTTP client without changing public exports.
```

Plan mode can run read-only exploration and ask clarifying questions via the interactive `question` tool when a decision affects scope or correctness.

## 10. Implement and review in Build mode

Switch to **Build** (`build`) to apply edits and run verification commands:

```text
Implement the timeout plan we just reviewed and run the relevant tests.
```

Use built-in slash workflows to inspect and verify results:

- `/review` — review uncommitted changes
- `/test` — add and run targeted regression tests
- `/security` — scan for hardcoded secrets and dependency advisories
- `/gate` — run incremental typechecks and impacted tests

## Next steps

- [Agents](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/agents.md) — understand built-in modes and create custom agents
- [Config](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/config.md) — configure `redcode.json(c)` and `.redcode/`
- [Tools](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/tools.md) — built-in file, shell, web, image, and analysis tools
- [Web UI](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/cli/web.md) — serve, pair, and authenticate browser sessions on port `4444`
- [Troubleshooting](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/troubleshooting.md) — diagnose service, network, permission, and tool issues
