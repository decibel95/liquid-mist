# Changelog

## 1.1.0

Colour update. The look of the frame, the font and the switches does not change.

- Light mode now has its own colours for grid, grid return, battery, gas, heat and water in the energy dashboard, and for the extra devices of power-flow-card-plus. Before, most of them shared one slate. Solar was already amber. Pairs that mean the same kind of thing share a hue on purpose.
- Climate modes now keep their own hue in light mode too (heat, cool, auto, dry), as they already did in dark mode.
- An active media player, for example one that is playing, now shows purple in both modes. This is the only change in dark mode: it was slate before.
- The colours are tunable. Each mode block of the theme starts with twelve `liquid-mist-*` variables (eight colours and four device colours). Change a value there and every place that colour is used follows. See "Tune the colours" in the README.
- The power-flow-card-plus and apexcharts-card snippets use the new palette. The chart series colours now have eight distinct colours in a fixed order.
- New page docs/colours.md with every palette colour and its contrast, and a clearer README: the colours section, the note about the font and the list of checks.
- `docs/variables.md` now shows the colour each variable resolves to.

## 1.0.0

First release.

- One theme, Liquid Mist, with a light and a dark mode in the same file.
- Glass cards and badges with one blur, rounded corners (26 px cards, 18 px badges) and the Liquid Inter font.
- A soft Mist background for the dashboard.
- All 86 Home Assistant state colours in a quiet palette: slate for normal states, amber for warnings, red for problems.
- Colours for the energy dashboard.
- Switches use the Mist primary when on (`ha-switch-checked-*` variables), instead of the Home Assistant blue.
- Optional snippets for calendar-card-pro (the `now_color` card option), power-flow-card-plus and apexcharts-card (card-mod). The theme works without them.
