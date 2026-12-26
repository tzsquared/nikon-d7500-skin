# Nikon D7500 skin

**English** | [Italiano](README.it.md)

A minimal dark skin for the Nikon D7500 menus and shooting info screen. Same functions and same Nikon limits, different look.

**[Try the menus in your browser](https://tzsquared.github.io/nikon-d7500-skin/)**

![Photo menu, info screen and setup menu with the skin](images/hero.png)

> [!WARNING]
> **This has never run on a real camera.** Every picture here is a computer render, not a photo. Installing modified firmware can permanently brick the camera, and no recovery is known for a D7500 that no longer starts. Do not try it on a camera you need.

## Wanted: someone with a spare D7500

I need my D7500, so I can't be the first to try this. If you own one you no longer rely on, and you accept that it may never turn on again, [fill in the test request](../../issues/new?template=test-request.yml) **before** flashing anything.

The order matters:

1. **One-colour test.** One byte of data changes: menu labels turn from white to yellow. It only answers "does the camera accept it and start?"
2. **Going back.** Check that the official 1.12 can be installed again.
3. **The skin**, only if both steps above worked.

![One-colour test: stock on the left, modified on the right](images/one-colour.png)

## What it looks like

![Before and after](images/before-after.png)

![The six main menus](images/menus.png)

The renders are drawn from the modified firmware data (positions, colours, images, texts). Letter shapes come from a Mac font, so they will differ on the camera.

## Build the file

This repo contains **no Nikon firmware**. It contains differences that only work together with your own copy of the official file.

1. Download firmware C 1.12 from [Nikon](https://downloadcenter.nikonimglib.com/) and extract `D7500_0112.bin`.
2. Run one of these (Python 3, nothing to install):

```sh
python3 apply.py D7500_0112.bin one-colour one-colour.bin
python3 apply.py D7500_0112.bin skin-en skin.bin
```

Use `skin-it` instead of `skin-en` for the Italian version. The script checks both the input and the result, and never overwrites a file.

## What is known and what is not

| | Status |
| --- | --- |
| Rebuilding the stock file | Byte-identical, with every known checksum recomputed from zero |
| Modified files | Two independent tools produce the same file; all known checksums are correct |
| 12 header bytes (0x14–0x1f) | Meaning unknown, copied from the stock file |
| Does a D7500 accept modified firmware? | [One owner reports yes](https://github.com/Hiburger/d7500-fw-research), with different changes |
| Going back to stock | Not tested by anyone I know of |
| This skin on a camera | **Never tested** |

Known limits:

- **English or Italian, one per file.** Set the camera to the same language. In any other language the original menu names stay and may not fit the small tiles, while mode names and info screen labels stay in the language of the file, because they are pictures.
- The up/down selector moves through the tiles in reading order.
- The movie info screen shares positions with the photo one and was not refined.
- Submenus, "My Menu" and playback keep Nikon's layout, with some of the new colours and icons.

## Change the skin

`skin/menu.py` draws the menus, `skin/shot.py` the info screen, and `skin/names.en.txt` holds the short menu names. They need macOS (system fonts), `numpy`, `pillow`, and [open-camera-firmware](https://github.com/iampaulc/open-camera-firmware) to unpack and repack:

```sh
node open-camera-firmware.mjs unpack D7500_0112.bin fw
python3 skin/build.py fw/b1450_112.bin new-module.bin en preview.html
mv new-module.bin fw/b1450_112.bin
node open-camera-firmware.mjs repack fw modified.bin
python3 skin/diff.py D7500_0112.bin modified.bin patches/my-skin.xor.gz
```

`python3 skin/demo.py b1450_112.bin - en`, with the original module, redraws the browser demo in `docs/` (needs Chrome).

The addresses are explained in [docs/FIRMWARE-MAP.md](docs/FIRMWARE-MAP.md).

## Credits

- [open-camera-firmware](https://github.com/iampaulc/open-camera-firmware) and [Nikon-Expeed-4-and-5-firmware-tool](https://github.com/LuoStickmin/Nikon-Expeed-4-and-5-firmware-tool): container format and checksums
- [nikon-d7500-firmware-notes](https://github.com/noahengelking/nikon-d7500-firmware-notes) and [d7500-fw-research](https://github.com/Hiburger/d7500-fw-research): D7500 research
- [ocf-archive](https://github.com/ocf-archive/nikon-d7500-firmware-tools): decompiled code used to check the menu paging

Built with the help of Claude (AI).

The code is under the [MIT licence](LICENSE), without any warranty. Not affiliated with or endorsed by Nikon. Nikon's firmware, names and icons belong to Nikon.
