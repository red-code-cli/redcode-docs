---
title: Platform Support
description: RedCode CLI ships Linux ARM64 binaries in glibc and musl flavours. Check which archive matches your distribution, what each release contains, and how to verify a download.
---

# Platform Support

RedCode CLI publishes **Linux ARM64 (aarch64)** binaries only, in two libc flavours. Pick the one that matches your distribution before installing — the wrong libc is the most common first-run failure.

## Supported targets

| Target | Archive | Typical systems |
|---|---|---|
| Linux ARM64 (glibc) | `redcode-linux-arm64.tar.gz` | Debian, Ubuntu, Fedora, Arch ARM64, PRoot Linux |
| Linux ARM64 (musl) | `redcode-linux-arm64-musl.tar.gz` | Alpine, minimal containers, static-friendly environments |

## Which build do I need?

Run this on the machine that will host RedCode:

```sh title="terminal"
ldd --version
```

- Output mentions **GLIBC** → use the `glibc` archive.
- The command is missing, or the system is Alpine → use the `musl` archive.

Alpine needs `libstdc++` installed alongside the musl build.

## What each release contains

| File | Purpose |
|---|---|
| `redcode-linux-arm64.tar.gz` | The `glibc` binary |
| `redcode-linux-arm64-musl.tar.gz` | The `musl` binary |
| `SHA256SUMS` | Exact integrity checksums for every asset |
| `BUILD-INFO.txt` | Upstream source metadata and build details |

Every release is smoke-tested on both binaries with QEMU ARM64 in CI before publishing, so a broken build fails the pipeline rather than your machine.

## Verify a download

```sh title="terminal"
sha256sum -c SHA256SUMS --ignore-missing
```

A single `OK` line per file is what you want. Anything else means the archive is truncated or altered — download it again.

## Unsupported platforms

| Platform | Status |
|---|---|
| Linux x86_64 | Not published |
| macOS (Intel or Apple Silicon) | Not published |
| Windows | Not published — use a Linux ARM64 container or WSL on an ARM64 host |
| 32-bit ARM | Not published |

## Related

- [Quickstart](/quickstart/) — install steps for both archives.
- [Troubleshooting](/troubleshooting/) — what to check when the binary will not start.
