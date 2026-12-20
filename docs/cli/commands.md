---
title: "CLI commands"
description: "Reference for the RedCode CLI (redcode) commands and flags."
---

Every command accepts `--help` for its full flag list, for example `redcode run --help`. Some server-backed commands accept `--standalone` to run a private server or `--server <url>` to target a specific one; check the command's help for its supported flags.

## run

Sends a message and prints the reply without opening the interactive interface.

```bash
$ redcode run "Explain this repository"
```

### CI

In CI, pass a provider API key as a secret and use standalone mode so the private server receives it. For example, this GitHub Actions job reviews the checked-out repository:

```yaml
name: Redcode review
on: [pull_request]

jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Install RedCode CLI (Linux ARM64)
        run: |
          BASE="https://github.com/red-code-cli/redcodecli/releases/latest/download"
          curl -fsSL -o SHA256SUMS "$BASE/SHA256SUMS"
          curl -fsSL -o redcode-linux-arm64.tar.gz "$BASE/redcode-linux-arm64.tar.gz"
          sha256sum -c SHA256SUMS --ignore-missing
          mkdir -p "$HOME/.redcode/bin"
          tar -xzf redcode-linux-arm64.tar.gz -C "$HOME/.redcode/bin" redcode
          chmod +x "$HOME/.redcode/bin/redcode"
          echo "$HOME/.redcode/bin" >> "$GITHUB_PATH"
      - run: redcode run --standalone --model anthropic/claude-sonnet-5-5 "Review this repository for correctness and summarize any issues."
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
```

Choose a model.

```bash
$ redcode run --model anthropic/claude-sonnet-5-5 "Refactor parseToken"
```

Continue the last session.

```bash
$ redcode run --continue "Now handle the expired case"
```

Emit newline-delimited JSON for scripts.

```bash
$ redcode run --format json "List the TODO comments"
```

Attach files to the message.

```bash
$ redcode run --file src/server.ts --file src/client.ts "Review these for bugs"
```

Run with a specific agent.

```bash
$ redcode run --agent build "Fix the failing test"
```

Continue a specific session.

```bash
$ redcode run --session ses_4f2a1c "Check edge cases"
```

Auto-approve permissions that are not explicitly denied.

```bash
$ redcode run --auto "Fix the failing test"
```

Create the session archived so scripted or CI runs stay out of session lists and the inbox. The session still exists: `redcode session list` includes it, and you can open it by ID.

```bash
$ redcode run --archived "Review this diff"
```

View all subcommands and flags.

```bash
$ redcode run --help
```

## mini

Starts the minimal interactive interface instead of the full-screen TUI.

```bash
$ redcode mini
```

Continue the last session.

```bash
$ redcode mini --continue
```

Start with a model and an initial prompt.

```bash
$ redcode mini --model anthropic/claude-sonnet-5-5 --prompt "Summarize this repository"
```

Continue a specific session.

```bash
$ redcode mini --session ses_4f2a1c
```

View all subcommands and flags.

```bash
$ redcode mini --help
```

## session

Manages sessions.

```bash
$ redcode session list
```

Limit the list and print JSON.

```bash
$ redcode session list --max-count 20 --format json
```

Delete a session and its child sessions.

```bash
$ redcode session delete ses_9c1b08
```

Export session data as JSON.

```bash
$ redcode session export ses_4f2a1c
```

Redact sensitive transcript and file data when exporting.

```bash
$ redcode session export ses_4f2a1c --sanitize
```

Import session data from a JSON file or URL.

```bash
$ redcode session import session.json
```

Import into a specific directory.

```bash
$ redcode session import session.json --directory ~/code/project
```

View all subcommands and flags.

```bash
$ redcode session --help
```

## auth

Manages AI providers and credentials.

```bash
$ redcode auth list
```

List them as JSON.

```bash
$ redcode auth list --format json
```

Log in to a provider.

```bash
$ redcode auth login anthropic
```

Log in with a specific authentication method.

```bash
$ redcode auth login anthropic --method key
```

Log out of a saved account.

```bash
$ redcode auth logout anthropic work
```

Switch the active account for an integration.

```bash
$ redcode auth switch anthropic work
```

Export saved credentials and import them on another machine. The file contains secrets.

```bash
$ redcode auth export anthropic > credentials.json
$ redcode auth import credentials.json
```

View all subcommands and flags.

```bash
$ redcode auth --help
```

## models

Lists every available model.

```bash
$ redcode models
```

View all subcommands and flags.

```bash
$ redcode models --help
```

## mcp

Manages MCP (Model Context Protocol) servers.

```bash
$ redcode mcp list
```

Add a remote server.

```bash
$ redcode mcp add context7 --url https://mcp.context7.com/mcp
```

Add a local server to the global config.

```bash
$ redcode mcp add everything --global -- npx -y @modelcontextprotocol/server-everything
```

Add a local server with an environment variable.

```bash
$ redcode mcp add everything --env LOG_LEVEL=debug -- npx -y @modelcontextprotocol/server-everything
```

Add a remote server with a header.

```bash
$ redcode mcp add context7 --url https://mcp.context7.com/mcp --header CONTEXT7_API_KEY=secret
```

Authenticate with an OAuth-capable remote server.

```bash
$ redcode mcp auth sentry
```

Remove stored OAuth credentials for a server.

```bash
$ redcode mcp logout sentry
```

View all subcommands and flags.

```bash
$ redcode mcp --help
```

## plugin

Manages plugins.

```bash
$ redcode plugin list
```

Include built-in server plugins.

```bash
$ redcode plugin list --builtin
```

Install a plugin and add it to the global configuration.

```bash
$ redcode plugin add @example/opencode-tui
```

Check package plugins for updates.

```bash
$ redcode plugin check
```

Update package plugins.

```bash
$ redcode plugin update
```

Remove a plugin from global configuration.

```bash
$ redcode plugin remove @example/opencode-tui
```

View all subcommands and flags.

```bash
$ redcode plugin --help
```

## stats

Shows shareable usage statistics.

```bash
$ redcode stats
```

Show the last 7 days.

```bash
$ redcode stats --days 7
```

Show model usage.

```bash
$ redcode stats --models
```

Show cost and token details.

```bash
$ redcode stats --cost
```

Print JSON instead of a report.

```bash
$ redcode stats --json
```

Show only the current project.

```bash
$ redcode stats --project .
```

View all subcommands and flags.

```bash
$ redcode stats --help
```

## serve

Starts the API and web server. See [Web](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/cli/web.md).

```bash
$ redcode serve
```

Bind to all interfaces on a fixed port.

```bash
$ redcode serve --hostname 0.0.0.0 --port 4444
```

Allow a browser client from another origin.

```bash
$ redcode serve --cors https://app.example.com
```

View all subcommands and flags.

```bash
$ redcode serve --help
```

## pair

Prints one-time links, plus a QR code of the first one, that sign a browser or
app in to the server. Links expire after 5 minutes and work once.

```bash
$ redcode pair
```

Use an external URL in the links.

```bash
$ redcode pair --url https://dev.example.com
```

Pair from anywhere through an OpenTunnel remote address. This exposes the
server to the internet, so the first time it enables remote access it explains
this and asks you to accept. See [Remote access](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/cli/web.md#remote-access).

```bash
$ redcode pair --remote
```

Accept without a prompt, for example in a script without a terminal.

```bash
$ redcode pair --remote --yes
```

View all subcommands and flags.

```bash
$ redcode pair --help
```

## service

Manages the background server. See [Web](https://raw.githubusercontent.com/red-code-cli/redcode-docs/main/docs/cli/web.md).

```bash
$ redcode service start
```

Restart it.

```bash
$ redcode service restart
```

Show its status.

```bash
$ redcode service status
```

Stop it.

```bash
$ redcode service stop
```

Read a setting.

```bash
$ redcode service get hostname
```

Set a setting.

```bash
$ redcode service set hostname 0.0.0.0
```

Allow an extra CORS origin.

```bash
$ redcode service set cors https://app.example.com
```

Pass an environment variable to the server process.

```bash
$ redcode service set env OPENCODE_LOG_LEVEL DEBUG
```

Reset a setting to its default.

```bash
$ redcode service unset hostname
```

View all subcommands and flags.

```bash
$ redcode service --help
```

## reload

Reloads configuration without restarting the server. Running sessions continue with fresh services at the next step boundary.

```bash
$ redcode reload
```

## api

Makes a request to the running server.

```bash
$ redcode api GET /api/session
```

Call an operation ID with a query parameter.

```bash
$ redcode api session.list --param limit=10
```

Send a JSON body.

```bash
$ redcode api session.create --data '{"title": "New session"}'
```

Add a request header.

```bash
$ redcode api GET /api/session -H "accept: application/json"
```

View all subcommands and flags.

```bash
$ redcode api --help
```

## acp

Starts an Agent Client Protocol server over stdin and stdout for editor integrations. It runs until the client closes the connection.

```bash
$ redcode acp
```

View all subcommands and flags.

```bash
$ redcode acp --help
```

## debug

Provides debugging and troubleshooting tools.

```bash
$ redcode debug agents
```

List configuration sources.

```bash
$ redcode debug config
```

Write a heap snapshot of the running background server and print its path.

```bash
$ redcode debug heap-dump
```

Write the snapshot into a directory of your choice.

```bash
$ redcode debug heap-dump --directory ./snapshots
```

Show global paths.

```bash
$ redcode debug paths
```

Print a single path.

```bash
$ redcode debug paths db
```

View all subcommands and flags.

```bash
$ redcode debug --help
```

## upgrade

Upgrades RedCode to the latest or a specific version. Alias: `update`.

```bash
$ redcode upgrade
```

Upgrade to a specific version with a specific package manager.

```bash
$ redcode upgrade 2.0.21 --method bun
```

View all subcommands and flags.

```bash
$ redcode upgrade --help
```

## uninstall

Stops background services, removes the global cache, and uninstalls RedCode. Session data, configuration, and
state are not removed.

```bash
$ redcode uninstall
```

Preview what would be removed.

```bash
$ redcode uninstall --dry-run
```

View all subcommands and flags.

```bash
$ redcode uninstall --help
```
