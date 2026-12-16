# Colours

The twelve palette variables of Liquid Mist and how readable each colour is on the card glass. This file is generated: run `python3 scripts/validate.py --write-docs`.

## Palette

| Variable | Role | Light | On glass | Icon on circle | Dark | On glass | Icon on circle |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `--liquid-mist-accent` | Ink, the primary colour | `#10141b` | 16.85 | 10.98 | `#e9edf5` | 15.87 | 9.07 |
| `--liquid-mist-neutral` | Slate: active and ok states | `#64748b` | 4.35 | 3.42 | `#d5dce6` | 13.49 | 8.14 |
| `--liquid-mist-warm` | Amber: lights on, solar, warnings | `#b45309` | 4.59 | 3.51 | `#facc15` | 12.16 | 7.68 |
| `--liquid-mist-alert` | Errors and alerts | `#dc2626` | 4.41 | 3.25 | `#f87171` | 6.73 | 5.01 |
| `--liquid-mist-blue` | Grid, cooling, water | `#1977c2` | 4.30 | 3.33 | `#5ab0ff` | 8.06 | 5.65 |
| `--liquid-mist-orange` | Gas, heat, heating | `#8f4600` | 6.30 | 4.65 | `#ff9447` | 8.49 | 5.95 |
| `--liquid-mist-purple` | Grid return, auto, media playing | `#7768c5` | 4.20 | 3.30 | `#a99cff` | 7.88 | 5.54 |
| `--liquid-mist-turquoise` | Battery, dry | `#00837b` | 4.23 | 3.27 | `#40d3c8` | 10.08 | 6.70 |

The four device variables (`--liquid-mist-device-1` to `--liquid-mist-device-4`) are for power-flow-card-plus. By default they point at orange, purple, turquoise and blue.

## Text

Text on the card glass, in the same way:

- Light mode: primary text 16.85, secondary text 5.00
- Dark mode: primary text 17.21, secondary text 10.12

## Method

Contrast is the WCAG 2 ratio of relative luminance, with the sRGB threshold 0.03928. The glass is the card background laid over the plain page colour, without rounding: in light mode `rgba(248,249,252,.72)` over `#e7e9ee`, in dark mode `rgba(18,20,26,.78)` over `#0b0e14`. The first number for a colour is the colour on the glass. The tile circle is the colour at 20 % over the glass, which is how Home Assistant draws the background of a tile icon, and the second number is the icon in the colour on that circle. Numbers have two decimals.

Every palette colour is at least 3.0 on the glass, the limit for graphics and icons (WCAG 1.4.11). The light hues are made for graphics: lines, rings, icons and fills. Do not use them for small text.
