"""python3 skin/demo.py b1450_112.bin - en   ridisegna docs/off.png, docs/on.png e docs/screens.js per la demo (serve Chrome)"""
import json, os, struct, subprocess, tempfile
from PIL import Image
import menu, shot

menu.new = new = shot.new
DOCS = os.path.join(menu.HERE, '..', 'docs')


class Every:  # uguale a qualunque riga: disegna tutti i riquadri come selezionati
    def __eq__(self, other): return True


pages, off, on = [], [], []
for name in sorted(menu.SEC, key=lambda n: menu.SEC[n][2]):  # ordine delle schede sulla macchina
    page, title, tab = menu.SEC[name][:3]
    items, frames = (menu.U(new, a) - menu.B for a in (page + 12, menu.U(new, page + 4) - menu.B + 4))
    count = menu.U(new, page + 20) & 0xffff
    for first in range(0, count, 8):
        rows = range(first, min(count, first + 8))
        pages.append({'tab': tab, 'title': menu.text(new, title),
                      'items': [[menu.text(new, menu.U(new, items + 28 * r) & 0xffff).replace(' \ue55a', ''),
                                 *struct.unpack_from('<4H', new, frames + 8 * (r % 8))] for r in rows]})
        off.append(menu.screen(name, -1, first))
        on.append(menu.screen(name, Every(), first))
off.append(shot.shot())  # l'ultima schermata e' quella di scatto

for file, screens in ('off.png', off), ('on.png', on):
    with tempfile.TemporaryDirectory() as tmp:
        src, png = os.path.join(tmp, 'x.html'), os.path.join(tmp, 'x.png')
        open(src, 'w').write(f'<meta charset=utf-8><style>{menu.css}</style>' + ''.join(screens))
        subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless=new', '--disable-gpu', '--hide-scrollbars',
                        f'--user-data-dir={tmp}/profile', f'--window-size=640,{480 * len(off)}', f'--screenshot={png}', 'file://' + src],
                       check=True, stderr=subprocess.DEVNULL)
        Image.open(png).convert('RGB').quantize(256, dither=0).save(os.path.join(DOCS, file), optimize=True)
open(os.path.join(DOCS, 'screens.js'), 'w').write('const PAGES = ' + json.dumps(pages, ensure_ascii=False, separators=(',', ':')) + '\n')
