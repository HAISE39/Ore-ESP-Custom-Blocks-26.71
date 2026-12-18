#!/usr/bin/env python3
"""Build the 1.26.71.1 (26.71) port of Ore ESP (Custom Blocks).

Input: in/OreESP-custom-blocks-original.levipack (the original 1.26.66.1 mod by Zxwmwmwm)
Output: out/OreESPCustomBlocks-1.0.0hf2-custom.4-rc.1-port.26.71-arm64-v8a.levipack

The mod is closed-source, so the port patches the RenderLevel signature
(offset 0xa650 in liboreesp.so) to the 26.71-compatible pattern from the
BedrockTools signature dictionary, and updates the manifest to 1.26.71.1.
"""
import hashlib
import io
import json
import os
import zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC_ZIP = os.path.join(ROOT, 'in', 'OreESP-custom-blocks-original.levipack')
OUT_DIR = os.path.join(ROOT, 'out')
OUT_NAME = 'OreESPCustomBlocks-1.0.0hf2-custom.4-rc.1-port.26.71-arm64-v8a.levipack'

# Old RenderLevel signature (1.26.66.1), 48 tokens / 110 chars
OLD_PREFIX = '? ? ? D1 ? ? ? FD ? ? ? 6D ? ? ? 6D ? ? ? 6D ? ? ? A9'
# New RenderLevel signature (works on 26.71), 49-token prefix = 110 chars,
# from BedrockTools signature dictionary (main branch)
NEW_SIG = ('? ? ? D1 ? ? ? FD ? ? ? 6D ? ? ? 6D ? ? ? 6D ? ? ? A9 ? ? ? F9 '
           '? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? 91 57')
SIG_OFFSET = 0xA650
SIG_LEN = 110

FIXED_TIME = (2026, 12, 18, 0, 0, 0)


def read_zip(path):
    files = {}
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            files[name] = z.read(name)
    return files


def main():
    files = read_zip(SRC_ZIP)

    so = bytearray(files['liboreesp.so'])
    assert so[:4] == b'\x7fELF', 'liboreesp.so is not an ELF file'
    old = so[SIG_OFFSET:SIG_OFFSET + SIG_LEN].decode()
    assert old.startswith(OLD_PREFIX), 'unexpected signature at 0xa650: %r' % old
    assert so[SIG_OFFSET + SIG_LEN] == 0, 'signature slot is not NUL-terminated'
    assert len(NEW_SIG) == SIG_LEN, 'new signature must be 110 chars'
    so[SIG_OFFSET:SIG_OFFSET + SIG_LEN] = NEW_SIG.encode()
    assert so[SIG_OFFSET + SIG_LEN] == 0
    files['liboreesp.so'] = bytes(so)

    manifest = json.loads(files['manifest.json'])
    manifest['version'] = '1.0.0hf2-custom.4-rc.1-port.26.71'
    manifest['minecraft_versions'] = ['1.26.71.1']
    manifest['description'] = (
        'Ore ESP with optional exact-ID targets and a 0\u20131,000 tick scan '
        'interval; ported to 1.26.71.1 (26.71) ARM64.'
    )
    files['manifest.json'] = (json.dumps(manifest, indent=2, ensure_ascii=False)
                              + '\n').encode('utf-8')

    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, OUT_NAME)
    with zipfile.ZipFile(out_path, 'w', zipfile.ZIP_DEFLATED) as z:
        for name in ('manifest.json', 'liboreesp.so', 'LICENSE', 'icon.png'):
            info = zipfile.ZipInfo(name, date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, files[name])

    data = open(out_path, 'rb').read()
    assert zipfile.ZipFile(io.BytesIO(data)).testzip() is None
    print('wrote', out_path, len(data), 'bytes')
    print('sha256', hashlib.sha256(data).hexdigest())


if __name__ == '__main__':
    main()
