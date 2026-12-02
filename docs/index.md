---
title: "Intro"
description: "Install Redcode, the open source coding agent, as a CLI, desktop app, web app, or Docker image, then connect a model provider."
---

Redcode is an open source coding agent. It’s available as a terminal-based interface, desktop app, or web app.


## CLI

<CodeTabs
  id="install"
  label="Install method"
  tabs={[
    { label: "curl", code: "curl -fsSL https://opencode.ai/v2/install | bash" },
    { label: "homebrew", code: "brew install anomalyco/tap/opencode-v2" },
    { label: "npm", code: "npm install -g @opencode/cli" },
    { label: "bun", code: "bun install -g --trust @opencode/cli" },
    { label: "pnpm", code: "pnpm add -g --allow-build=@opencode/cli @opencode/cli" },
    { label: "yarn", code: "yarn global add @opencode/cli" },
    { label: "vite+", code: "vp install -g @opencode/cli" },
    { label: "aur", code: "paru -S opencode-beta" },
    { label: "mise", code: "mise use -g opencode" },
  ]}
/>

The npm package uses a postinstall script to select the native `redcode` binary for your platform. The Bun and pnpm commands
explicitly allow the required script; Vite+ requires no additional flag. The mise command requires mise 2026.10.9 or later;
older versions install Redcode 1.

Windows package managers are not supported.


Download a standalone CLI binary for your platform.

- **macOS:** [Apple silicon](https://opencode.ai/update/api/latest/cli/opencode/opencode-darwin-arm64.zip) · [Intel](https://opencode.ai/update/api/latest/cli/opencode/opencode-darwin-x64.zip) · [Intel (baseline)](https://opencode.ai/update/api/latest/cli/opencode/opencode-darwin-x64-baseline.zip)
- **Windows:** [ARM64](https://opencode.ai/update/api/latest/cli/opencode/opencode-windows-arm64.zip) · [x64](https://opencode.ai/update/api/latest/cli/opencode/opencode-windows-x64.zip) · [x64 (baseline)](https://opencode.ai/update/api/latest/cli/opencode/opencode-windows-x64-baseline.zip)
- **Linux (glibc):** [ARM64](https://opencode.ai/update/api/latest/cli/opencode/opencode-linux-arm64.tar.gz) · [x64](https://opencode.ai/update/api/latest/cli/opencode/opencode-linux-x64.tar.gz) · [x64 (baseline)](https://opencode.ai/update/api/latest/cli/opencode/opencode-linux-x64-baseline.tar.gz)
- **Linux (musl):** [ARM64](https://opencode.ai/update/api/latest/cli/opencode/opencode-linux-arm64-musl.tar.gz) · [x64](https://opencode.ai/update/api/latest/cli/opencode/opencode-linux-x64-musl.tar.gz) · [x64 (baseline)](https://opencode.ai/update/api/latest/cli/opencode/opencode-linux-x64-baseline-musl.tar.gz)

## Desktop

Download the latest Redcode Desktop build for your platform.

- **macOS:** [Apple silicon](https://opencode.ai/update/api/latest/desktop/opencode/opencode-desktop-mac-arm64.dmg) · [Intel](https://opencode.ai/update/api/latest/desktop/opencode/opencode-desktop-mac-x64.dmg)
- **Windows:** [x64](https://opencode.ai/update/api/latest/desktop/opencode/opencode-desktop-win-x64.exe) · [ARM64](https://opencode.ai/update/api/latest/desktop/opencode/opencode-desktop-win-arm64.exe)
- **Linux (.deb):** [x64](https://opencode.ai/update/api/latest/desktop/opencode/opencode-desktop-linux-amd64.deb) · [ARM64](https://opencode.ai/update/api/latest/desktop/opencode/opencode-desktop-linux-arm64.deb)
- **Linux (.rpm):** [x64](https://opencode.ai/update/api/latest/desktop/opencode/opencode-desktop-linux-x86_64.rpm) · [ARM64](https://opencode.ai/update/api/latest/desktop/opencode/opencode-desktop-linux-aarch64.rpm)
- **Linux (AppImage):** [x64](https://opencode.ai/update/api/latest/desktop/opencode/opencode-desktop-linux-x86_64.AppImage) · [ARM64](https://opencode.ai/update/api/latest/desktop/opencode/opencode-desktop-linux-arm64.AppImage)


## Web

Access the Redcode web interface with the `redcode pair` command.

```bash
$ redcode pair

  Open a link to connect. Links work once and expire in 5 minutes.

  http://127.0.0.1:49374/auth/connect/...
```

## Docker

Docker images use versioned tags, for example `ghcr.io/anomalyco/opencode:2.0.0`. See [Docker](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/cli/web.md#docker) to run
the server in a container.

---

## Connect

Redcode has built-in support for many LLM providers. You can connect to them
directly [in the TUI](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/cli/providers.md) with `/connect`.

See [Providers](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/providers.md) to configure custom providers.

If you'd like easy access to the best coding models, you can try out
[Redcode Console](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/index.md).

You can also try [Redcode Go](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/console/go.md), a $10/month subscription
plan that grants you access to the best coding models.

---

## Customize

Make Redcode your own by editing the [Redcode config](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/config.md), [loading plugins](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/plugins.md), [connecting MCP
servers](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/mcp-servers.md), or [creating commands](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/commands.md). For terminal interface themes and keybindings, see [CLI
settings](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/cli/config.md).

---

## Learn

If you are interested in an in-depth course on Redcode, Boot.dev has created an excellent [AI Coding with
Redcode](https://www.boot.dev/courses/learn-ai-coding) course in consultation with our team. All the information in the course is
free to read and watch, though some interactive features may require payment.
