---
title: "Intro"
description: "Install RedCode CLI for Linux ARM64 (glibc or musl), verify SHA256SUMS, update via /update, and connect a model provider."
---

RedCode CLI (developed by Roshan Hacker) is a terminal and web coding agent for **Linux ARM64** (`glibc` and `musl`).

## 30-Second Quickstart (Linux ARM64)

```bash
BASE="https://github.com/red-code-cli/redcodecli/releases/latest/download"
curl -fsSL -o SHA256SUMS "$BASE/SHA256SUMS"
curl -fsSL -o redcode-linux-arm64.tar.gz "$BASE/redcode-linux-arm64.tar.gz"
sha256sum -c SHA256SUMS --ignore-missing
mkdir -p "$HOME/.redcode/bin"
tar -xzf redcode-linux-arm64.tar.gz -C "$HOME/.redcode/bin" redcode
chmod +x "$HOME/.redcode/bin/redcode"
export PATH="$HOME/.redcode/bin:$PATH"
redcode --version
redcode run "Summarize the files in this folder"
```

## Standalone Releases (Linux ARM64)

Download official verified binaries from [GitHub Releases](https://github.com/red-code-cli/redcodecli/releases/latest):

- **Linux ARM64 (`glibc`):** [redcode-linux-arm64.tar.gz](https://github.com/red-code-cli/redcodecli/releases/latest/download/redcode-linux-arm64.tar.gz) — Ubuntu, Debian, Termux proot
- **Linux ARM64 (`musl`):** [redcode-linux-arm64-musl.tar.gz](https://github.com/red-code-cli/redcodecli/releases/latest/download/redcode-linux-arm64-musl.tar.gz) — Alpine, minimal containers
- **Checksums:** [SHA256SUMS](https://github.com/red-code-cli/redcodecli/releases/latest/download/SHA256SUMS)
- **Build metadata:** [BUILD-INFO.txt](https://github.com/red-code-cli/redcodecli/releases/latest/download/BUILD-INFO.txt)

For **Alpine / `musl`**:

```bash
apk add --no-cache libstdc++
BASE="https://github.com/red-code-cli/redcodecli/releases/latest/download"
curl -fsSL -o SHA256SUMS "$BASE/SHA256SUMS"
curl -fsSL -o redcode-linux-arm64-musl.tar.gz "$BASE/redcode-linux-arm64-musl.tar.gz"
sha256sum -c SHA256SUMS --ignore-missing
mkdir -p "$HOME/.redcode/bin"
tar -xzf redcode-linux-arm64-musl.tar.gz -C "$HOME/.redcode/bin" redcode
chmod +x "$HOME/.redcode/bin/redcode"
```

## Updating

RedCode CLI checks `red-code-cli/redcodecli` GitHub Releases automatically:

- **TUI:** When a new release is published, the home screen shows `/update to install vX.Y.Z`. Run `/update` to download the matching `glibc` or `musl` archive, verify `SHA256SUMS`, and replace the running binary atomically.
- **CLI:** Run `redcode upgrade`.
- **Disable automatic checks:** Set `REDCODE_DISABLE_AUTOUPDATE=1` or `"update": "disable"` in `redcode.json` / `redcode.jsonc`.

## Web UI

Start the local Web UI on default port `4444`:

```bash
redcode serve
```

Or generate a one-time pairing link with `redcode pair`.

---

## Connect

RedCode supports connecting LLM providers directly [in the TUI](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/cli/providers.md) with `/connect`, or configuring custom OpenAI/Anthropic-compatible APIs in [Providers](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/providers.md).

---

## Customize

Configure RedCode through [Quickstart](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/quickstart.md), [Platform support](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/platforms.md), [Workspaces](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/workspaces.md), [Config](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/config.md), [Plugins](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/plugins.md), [MCP servers](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/mcp-servers.md), [Skills](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/skills.md), and [Commands](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/commands.md). For terminal themes and keybinds, see [CLI settings](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/cli/config.md).
