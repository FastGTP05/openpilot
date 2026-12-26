#!/usr/bin/env python3
"""Point comma's official ARM64 installer at 4OP using its reserved string fields.

This changes only the repository and branch strings. It does not rebuild or
modify executable instructions. Download the input from the official comma four
nightly installer, using the AGNOSSetup user agent and mici device header.
"""
import argparse
import hashlib
import json
from pathlib import Path


def prepare(data: bytes) -> bytes:
  if data[:6] != b'\x7fELF\x02\x01' or int.from_bytes(data[18:20], 'little') != 183:
    raise ValueError('Expected a little-endian ARM64 ELF installer')
  replacements = {
    b'https://github.com/commaai/openpilot.git?': b'https://github.com/FastGTP05/4OP.git?',
    b'nightly?': b'4OP?',
  }
  output = data
  for old, new in replacements.items():
    if output.count(old) != 1 or len(new) > len(old):
      raise ValueError(f'Unexpected installer string layout: {old!r}')
    output = output.replace(old, new.ljust(len(old), b' '), 1)
  assert len(output) == len(data)
  return output


if __name__ == '__main__':
  parser = argparse.ArgumentParser(description=__doc__)
  parser.add_argument('input', type=Path)
  parser.add_argument('output', type=Path)
  args = parser.parse_args()
  original = args.input.read_bytes()
  output = prepare(original)
  args.output.write_bytes(output)
  args.output.chmod(0o755)
  manifest = {
    'source_url': 'https://installer.comma.ai/commaai/nightly',
    'source_device_header': 'X-openpilot-device-type: mici',
    'source_sha256': hashlib.sha256(original).hexdigest(),
    'installer_sha256': hashlib.sha256(output).hexdigest(),
    'repository': 'https://github.com/FastGTP05/4OP.git',
    'branch': '4OP',
    'size': len(output),
  }
  args.output.with_suffix('.json').write_text(json.dumps(manifest, indent=2) + '\n')
  print(json.dumps(manifest, indent=2))
