---
title: "Platform support"
description: "Supported Linux ARM64 glibc and musl release targets, verification checksums, self-update behavior, and unverified environments."
---

RedCode CLI distributes prebuilt standalone binaries for **Linux ARM64** (`aarch64` / `arm64`) through [GitHub Releases](https://github.com/red-code-cli/redcodecli/releases).

## Supported release targets

| Target | Archive | C library | Typical environments |
| --- | --- | --- | --- |
| Linux ARM64 (`glibc`) | `redcode-linux-arm64.tar.gz` | glibc | Ubuntu, Debian, Fedora, Termux proot |
| Linux ARM64 (`musl`) | `redcode-linux-arm64-musl.tar.gz` | musl | Alpine Linux, minimal musl containers |

Each release also ships:

- `SHA256SUMS` — SHA-256 digests for verifying the downloaded archives.
- `BUILD-INFO.txt` — release build metadata.

## Verify your environment

Check CPU architecture and C library before downloading:

```bash
uname -m
ldd --version 2>&1 | head -n 1
```

Expected architecture output: `aarch64` or `arm64`.

On **Alpine Linux (`musl`)**, install the C++ runtime library required by the binary:

```bash
apk add --no-cache libstdc++
```

## Verify archive integrity

Always verify the archive against `SHA256SUMS` before extracting:

```bash
BASE="https://github.com/red-code-cli/redcodecli/releases/latest/download"
ARCHIVE="redcode-linux-arm64.tar.gz" # or redcode-linux-arm64-musl.tar.gz

curl -fsSL -o SHA256SUMS "$BASE/SHA256SUMS"
curl -fsSL -o "$ARCHIVE" "$BASE/$ARCHIVE"
sha256sum -c SHA256SUMS --ignore-missing
```

Extract only the `redcode` executable into a user-writable directory on `PATH`:

```bash
mkdir -p "$HOME/.redcode/bin"
tar -xzf "$ARCHIVE" -C "$HOME/.redcode/bin" redcode
chmod +x "$HOME/.redcode/bin/redcode"
```

## Updating

RedCode CLI (`v2.4.34` and newer) checks `red-code-cli/redcodecli` GitHub Releases for newer versions:

- **TUI:** Run `/update` when an update notice appears on the home screen.
- **CLI:** Run `redcode upgrade` (alias: `redcode update`).
- **Behavior:** The updater selects the matching `glibc` or `musl` archive, verifies `SHA256SUMS`, and replaces the standalone binary atomically.
- **Disable automatic checks:** Set `REDCODE_DISABLE_AUTOUPDATE=1` or configure `"update": "disable"` in `redcode.json` / `redcode.jsonc`.

## Unverified or unavailable targets

The following are **not** distributed as official RedCode CLI release assets at this time:

- Linux `x86_64` / `amd64` prebuilt binaries
- macOS prebuilt binaries
- Windows prebuilt binaries
- Official RedCode Docker container images

If you see references to `ghcr.io/anomalyco/opencode` or non-ARM64 installer scripts, those belong to upstream OpenCode rather than `red-code-cli/redcodecli` releases.
