"""python3 skin/build.py b1450_112.bin uscita.bin en|it [anteprime.html]   (macOS: usa i caratteri di sistema)"""
import sys
import menu, shot

open(sys.argv[2], 'wb').write(shot.new)
if len(sys.argv) > 4:
    menu.new = shot.new
    pages = [menu.screen(n) for n in menu.SEC]
    # le pagine dopo la prima: tutte, cosi' si vede qualunque riquadro fuori posto
    pages += [menu.screen(n, f, f) for n in menu.SEC for f in range(8, menu.U(menu.orig, menu.SEC[n][0] + 20) & 0xffff, 8)]
    pages += [shot.shot(), shot.shot(sp='8000', ap='5.6', iso='51200', left='999', mode=3403, ev=1), shot.shot(t=0)]
    open(sys.argv[4], 'w').write(f'<meta charset=utf-8><style>{menu.css}</style><div class=b>' + ''.join(pages) + '</div>')
