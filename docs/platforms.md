# Platform Support

RedCode CLI ships verified **Linux ARM64** binaries in two libc flavors:

| Target | Archive | Notes |
|---|---|---|
| Linux ARM64 (glibc) | `redcode-linux-arm64.tar.gz` | Standard Debian, Ubuntu, Fedora, Arch ARM64, PRoot Linux |
| Linux ARM64 (musl) | `redcode-linux-arm64-musl.tar.gz` | Alpine, minimal containers, static-friendly environments |

Every release includes:
- `SHA256SUMS` for exact integrity verification.
- `BUILD-INFO.txt` recording upstream source metadata and build details.
- QEMU ARM64 smoke tests executed on both `glibc` and `musl` binaries during CI.
