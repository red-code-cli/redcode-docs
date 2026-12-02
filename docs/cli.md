---
title: "CLI intro"
description: "Start the Redcode terminal interface, run prompts from scripts and CI, and manage the shared background service."
---

Run the CLI in a project to open the full-screen terminal interface:

```bash
redcode
```

Pass a directory to work in a different project:

```bash
opencode ~/code/my-project
```

Suggested terminals:

- [Ghostty](https://ghostty.org)
- [WezTerm](https://wezterm.org)
- [Alacritty](https://alacritty.org)
- [Kitty](https://sw.kovidgoyal.net/kitty/)

Truecolor support gives themes their most accurate colors; terminals without it use an approximation of the available
palette.

## Automation

Use `redcode run` to submit a prompt without opening the interactive interface. It is designed for scripts, CI jobs, and
other workflows that need model output directly in the terminal.

```bash
redcode run "Explain this repository"
```

## Mini

Use `redcode mini` to start Redcode's minimal interactive interface instead of the full-screen TUI.

```bash
redcode mini
```

Run `redcode mini --help` to see its session, model, agent, prompt, and replay options.

## Background service

By default, Redcode discovers or starts one shared background server for your user account. Every local Redcode client
connects to that server, which owns sessions, configuration, integrations, permissions, and tool execution.

Use `--standalone` to run with a private server, or `--server` to connect to a specific server URL:

```bash
redcode --standalone
opencode --server http://localhost:4444
```

To make private servers the default for CLI commands instead of starting the shared service, disable it:

```bash
redcode service set disabled true
redcode
```

This stops the running background service. `--server` still connects to an explicitly selected server; `redcode service start`
can still start the shared service explicitly. To return to automatic service use, run `redcode service unset disabled`.
Pairing requires the shared service and is unavailable while it is disabled.

See [Troubleshooting](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/troubleshooting.md) for shared service diagnostics and the [API reference](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/api.md) for server endpoints.

## Paths

Print a specific local path for use with other tools:

```bash
redcode debug paths db
sqlite3 "$(redcode debug paths db)"
```

The optional selector accepts `db`, `home`, `data`, `config`, `cache`, `state`, `tmp`, `bin`, `log`, or `repos` and prints
only the path and a newline. The database path respects the release channel and `REDCODE_DB`; relative database overrides
resolve under the data directory, and `:memory:` is printed as-is. This command does not start a server or open the database.

Omit the selector to show all paths with labels:

```bash
redcode debug paths
```

## Uninstall

Preview the files and installation that will be removed:

```bash
redcode uninstall --dry-run
```

Run `redcode uninstall` to confirm removal. Redcode stops registered background services and persistent terminals before
removing the global cache directory, which is shared by Redcode versions and channels. Session data, configuration, and
state are never removed.

- `--force` (`-f`) skips confirmation; use it for noninteractive removal.
- Package-manager installations use the detected package manager. Curl installations print the final command to remove
  the executable manually.
