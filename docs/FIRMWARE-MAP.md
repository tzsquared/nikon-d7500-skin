# D7500 C 1.12 interface map

Offsets are positions in `b1450_112.bin` (load address `0x10020000`). Found by static analysis; nothing here was confirmed on a camera. RAM data: `0x4007e688` is copied from file `0x1695f48` (more blocks in `skin/fw.py`).

## Shared

| What | Where |
| --- | --- |
| Palette, 761 colours, stored A B G R (711 = transparent) | `0x869200` |
| Images: 4132 PNG records of 20 bytes `{length, 0, 0, pointer, 0}` | `0x121f460` |
| Texts per language: offsets, strings, style (English = 1, Italian = 5) | `0xf8c03c`, `0xf8c0cc`, `0xf8c15c` |

1-bit images are tinted with a theme colour.

## Menus

| What | Where |
| --- | --- |
| Themes, 23 × 240 bytes: 30 `{type, colour}` pairs; text 0–5, background 6–17, border 18–23 | `0x869ec4` |
| Value image themes, 43 × 96 bytes | `0x86b454` |
| Item theme index → theme pair | `0x86c474` |
| Tab icons, 24 bytes per tab | `0x86c76c` |
| Section lines | `0x86c72c` |

A page is `{flags, layout, widgets, items, handlers, u16 item count, u16 items per page}`; an item is 28 bytes. A layout is `{rows, frames, texts, values}` with one 8-byte rectangle per row.

Paging (function `0x20a7de`): from the second page on, if the layout has more rows than the page shows, the first row used is `per_page * (rows / per_page)`. **A layout with 16 or more rows is therefore read out of bounds.** Keep 8 rows. Up/down moves by one item (`0x20b480`).

## Shooting info screen

| What | Where |
| --- | --- |
| 61 panel pointers | `0x128b238` |
| Draw function per panel | `0x86e748` |
| Text styles, 12 bytes: font, size in px, …, width % | `0x16a556c` |
| Text alignment per style | function `0x1fbc34` |
| Colours, 4 themes × 31 u16 (light, dark, light movie, dark movie) | `0x86e864` |
| Background image per theme | `0x128b354` |

Panel entries are 32 bytes: rectangle for the info screen at +6, second layout at +14, text slot at +22, type at +24. An empty rectangle hides an image. Nikon's largest text is 78 px; larger sizes are untested.

Panels: 2 mode, 3 shutter, 4 aperture, 5–8 lock/ISO/compensation, 15 flash, 16–17 exposure scale, 19 quality, 21 AF, 23 white balance, 24 battery, 25 shots left, 26 release mode, 27 metering, 33 Active D-Lighting.

## Open questions

- How images 2140–2299 (they look like AF frame parts) are selected. Do not treat them as free.
- Where text is actually rasterised, and whether it scales above 78 px.
