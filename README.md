# Ore ESP (Custom Blocks) - Port for Minecraft Bedrock 1.26.71.1

Port of the Levi Launcher mod `Ore ESP (Custom Blocks)` by Zxwmwmwm (`1.0.0hf2-custom.4-rc.1`) to Minecraft Bedrock 1.26.71.1 (26.71), arm64-v8a.

## Download

See the [Releases page](https://github.com/HAISE39/Ore-ESP-Custom-Blocks-26.71/releases/latest) for the installable `.levipack`:
`OreESPCustomBlocks-1.0.0hf2-custom.4-rc.1-port.26.71-arm64-v8a.levipack`

SHA-256: `fc8cc4777b885998a9b2fca6de20642629a9dbdd8e8bb37b302aeec887cd170a`

## What changed

- Patched `RenderLevel` signature (offset `0xa650` in `liboreesp.so`) to the 26.71-compatible pattern: 49-token prefix from the BedrockTools signature dictionary. The old pattern did not match 26.71 because the `RenderLevel` prologue changed.
- Updated `manifest.json`: `minecraft_versions` = `["1.26.71.1"]`, version `1.0.0hf2-custom.4-rc.1-port.26.71`, new description.
- The other 9 signatures were already compatible.

## Verification

All 10 signatures in the patched `liboreesp.so` match exactly once in the 1.26.71 `libminecraftpe.so`.

## Known limitation

The mod still contains Bedrock struct offsets tuned for 1.26.66.1 (for example `+0x228`, `+0x430`, `+0x614`, `+0xb0`, `+0x28`, `+0x18`, `+0x1e0`). These could not be checked without a device. If the game crashes or shows no ESP, send logcat lines for module `oresp.main`.

## Build

The GitHub Actions workflow (`.github/workflows/build-release.yml`) downloads the original 1.26.66.1 `.levipack`, runs `build_port.py`, and attaches the result to the release. `build_port.py` patches the original `liboreesp.so`, updates the manifest, and repackages the `.levipack`.

## License

MIT, (c) 2026 Zxwmwmwm. Original mod by Zxwmwmwm; see `LICENSE` in the `.levipack`.