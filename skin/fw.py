"""Lettura del modulo principale b1450_112.bin (D7500, firmware C 1.12). Gli indirizzi sono posizioni nel file."""
import base64, hashlib, struct, sys

BASE = 0x10020000
LANG = {'en': 1, 'it': 5}[sys.argv[3]]  # numero della lingua nelle tabelle dei testi
orig = open(sys.argv[1], 'rb').read()
# la build tocca indirizzi fissi: su qualsiasi altra versione scriverebbe a caso
assert hashlib.sha256(orig).hexdigest() == 'a53556974961b8836242720a21868bf4866af0af271edf3ead41a95129bf1763', 'serve b1450_112.bin del firmware 1.12 originale'

# blocchi di dati che il firmware copia in RAM all'avvio: (indirizzo RAM, indirizzo sorgente, lunghezza)
RAM = [(0x40000000, 0x11637d30, 0x2f098), (0x4002f0c0, 0x11666e00, 0x14fb4),
       (0x40044080, 0x1167bdc0, 0x3a180), (0x4007e688, 0x116b5f48, 0x6941c)]


def r2f(v):
    for d, s, n in RAM:
        if d <= v < d + n:
            return s + (v - d) - BASE


def U(d, o): return struct.unpack_from('<I', d, o)[0]


IMG = 0x121f460  # tabella immagini: {lunghezza, 0, 0, puntatore, 0}


def png(d, i): p = U(d, IMG + 20 * i + 12) - BASE; return d[p:p + U(d, IMG + 20 * i)]


def text(d, i, lang=LANG):
    t, s = U(d, 0xf8c03c + 4 * lang) - BASE, U(d, 0xf8c0cc + 4 * lang) - BASE
    return d[s + U(d, t + 4 * i):s + U(d, t + 4 * i + 4)].decode('utf-16le')


def uri(z): return 'data:image/png;base64,' + base64.b64encode(z).decode()


PANELS = [r2f(U(orig, 0x128b238 + 4 * i)) for i in range(61)]  # pannelli della schermata di scatto
