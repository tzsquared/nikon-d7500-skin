"""python3 skin/diff.py D7500_0112.bin modificato.bin patches/nome.xor.gz : salva solo le differenze (XOR), non il firmware."""
import gzip, sys

a, b = (open(p, 'rb').read() for p in sys.argv[1:3])
assert len(a) == len(b)
d = (int.from_bytes(a, 'little') ^ int.from_bytes(b, 'little')).to_bytes(len(a), 'little')
open(sys.argv[3], 'wb').write(gzip.compress(d, 9, mtime=0))
