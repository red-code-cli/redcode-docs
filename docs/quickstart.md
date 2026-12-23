# Quickstart

Install **RedCode CLI** on Linux ARM64 (`glibc` or `musl`) and launch your first session.

## Install

### Option 1: npm / Node.js

```sh
npm install -g redcode-cli
```

### Option 2: GitHub Release Tarball

Download `redcode-linux-arm64.tar.gz` (glibc) or `redcode-linux-arm64-musl.tar.gz` (musl) from [GitHub Releases](https://github.com/red-code-cli/redcodecli/releases/latest) and verify with `SHA256SUMS`:

```sh
sha256sum -c SHA256SUMS --ignore-missing
tar -xzf redcode-linux-arm64.tar.gz
install -m 755 redcode ~/.local/bin/redcode
```

## Update

Inside RedCode CLI, run:

```text
/update
```

RedCode checks `red-code-cli/redcodecli` GitHub Releases, verifies checksums against `SHA256SUMS`, and updates cleanly in place.

## First Run

```sh
redcode
```

- Opens in `~/redcode-workspace` unless you pass a project directory or set `REDCODE_WORKSPACE_DIR`.
- Starts in **Chat** mode by default. Switch between **Chat**, **Plan**, and **Build** from the composer mode selector.
- Launch the Web UI on port `4444`:

```sh
redcode serve
```
