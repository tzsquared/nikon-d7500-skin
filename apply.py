#!/usr/bin/env python3
"""Build a modified D7500 firmware from YOUR copy of Nikon's official D7500_0112.bin.

    python3 apply.py D7500_0112.bin one-colour out.bin
    python3 apply.py D7500_0112.bin skin-en out.bin
    python3 apply.py D7500_0112.bin skin-it out.bin
"""
import gzip
import hashlib
import os
import sys

STOCK = '47e795e1164d4fcd45d53db48d618979053b57d757ec5d213e1bb211809ba0ee'
PATCHES = {
    'one-colour': ('1-one-colour.xor.gz', '963ef092366d8b4626b9ae80c0acd9cca6387520c754fab99f6482a6e82d2d9a'),
    'skin-en': ('2-skin-en.xor.gz', 'f46df572a1b9c2ead576ca8e892840c70c4295d92849a19371b81d1f25952a96'),
    'skin-it': ('2-skin-it.xor.gz', '15ff682c61bf9e14646bb1b867c4a6ba28a2c940d6528e80472fd040d89b0cf2'),
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


if len(sys.argv) != 4 or sys.argv[2] not in PATCHES:
    sys.exit(__doc__)
stock = open(sys.argv[1], 'rb').read()
if sha(stock) != STOCK:
    sys.exit('This is not the official D7500 firmware C 1.12. Nothing was written.')
name, want = PATCHES[sys.argv[2]]
delta = gzip.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'patches', name)).read()
out = (int.from_bytes(stock, 'little') ^ int.from_bytes(delta, 'little')).to_bytes(len(stock), 'little')
if sha(out) != want:
    sys.exit('The result does not match the expected checksum. Nothing was written.')
with open(sys.argv[3], 'xb') as f:  # 'x': never overwrites an existing file, such as the stock firmware
    f.write(out)
print('Written', sys.argv[3], '- NEVER TESTED ON A REAL CAMERA. Read the README before using it.')
