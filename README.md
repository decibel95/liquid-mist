# Liquid Mist

A Home Assistant theme in the Liquid look: glass cards with one blur, one radius, one font and a quiet set of colours. It is made for light and dark mode and works on its own, with no card-mod and no custom cards.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/dark.png">
  <img src="docs/screenshots/light.png" alt="A Home Assistant dashboard with the Liquid Mist theme" width="720">
</picture>

## Install

### From the HACS catalog

Liquid Mist is listed in HACS. HACS is built into Home Assistant 2026.11 and later as the Marketplace.

1. Open HACS (Marketplace) and search for **Liquid Mist**.
2. Select it and choose **Download**.
3. Go on to [Use](#use).

### Fallback A: HACS custom repository

1. In HACS open the three dots, then **Custom repositories**.
2. Add `https://github.com/decibel95/liquid-mist`
3. Choose the type **Theme** and press Add, then download **Liquid Mist**.

### Fallback B: manual

1. Copy `themes/liquid-mist.yaml` to `config/themes/liquid-mist.yaml` on your Home Assistant.
2. In `configuration.yaml` add:

   ```yaml
   frontend:
     themes: !include_dir_merge_named themes
   ```

3. Restart Home Assistant, or reload the themes as described below.

## Use

1. Reload the themes: Developer tools, Actions, `frontend.reload_themes` (or restart Home Assistant).
2. Open your Profile and under **Theme** pick **Liquid Mist**.
3. Pick the mode in the same place: **Auto**, **Light** or **Dark**. One theme holds both.

## What it changes

- The frame of every card and badge: glass background, a one pixel edge and the shine and shadow of the Liquid tile.
- One blur on every `ha-card` and `ha-badge`, through `ha-card-backdrop-filter`.
- One corner radius: 26 px for cards and 18 px for badges.
- The font: the Liquid Inter stack for body and headings.
- The base colours: dashboard background (the Mist gradient), text, dividers, primary, error, warning and success.
- A palette of twelve variables (`--liquid-mist-*`) that all the role colours below point at. You can tune it, see [Tune the colours](#tune-the-colours).
- Switches: the on state of every Home Assistant switch (entity rows, dialogs) uses the Mist primary (near black in light mode, near white in dark mode) instead of the Home Assistant blue. The theme sets the `ha-switch-checked-*` variables for this.
- All 86 state colours of Home Assistant (lights, locks, alarms, climate, batteries, weather and the rest), plus `state-climate-heat_cool-color` as an alias of the heat-cool colour.
- The energy dashboard colours (solar, grid, battery, gas, heat, water and non-fossil). Grid, grid return, solar, battery and gas now have distinct hues in light mode too, so the energy dashboard no longer shows one slate. Pairs that mean the same kind of thing share one hue on purpose (grid and water are blue, gas and heat are orange, battery in and out are turquoise).
- Light mode has its own hues for graphics (lines, rings, icons and fills): blue, orange, purple and turquoise, chosen to be at least 3:1 on the card glass.
- An active media player, for example one that is playing, is purple in both modes.
- Climate modes (heat, cool, auto, dry) have their own hue in light mode too.

The states stay neutral on purpose: states that are on or fine use one slate, warnings use amber and problems use red. There is no green. Colour with a meaning (energy, climate, media) uses the palette hues.

Every variable with its light and dark value is listed in [docs/variables.md](docs/variables.md).

## What it does not change

- Liquid Home and Liquid Climate cards draw their own glass on their own host and do not use `ha-card`, so they never get a second glass layer from this theme.
- The theme does not set any `--lc-*` variable. Those belong to the cards.
- Third-party cards read the theme variables they know. What they colour by themselves is described in [docs/third-party-cards.md](docs/third-party-cards.md).

### About the font

A theme cannot load fonts. `Liquid Inter` exists only once a Liquid Home or Liquid Climate bundle has loaded on the page. Until then (and on dashboards without those cards) the stack falls back to `Inter` if it is installed, otherwise to the system font. Liquid Home and Liquid Climate cards do not read the colour variables of this theme.

## Tune the colours

Home Assistant has no theme editor, so you tune the theme by editing a copy of it. Do not edit `themes/liquid-mist.yaml` in place: a HACS update overwrites that file.

1. Copy `themes/liquid-mist.yaml` to your `config/themes` folder under a new name, for example `my-mist.yaml`.
2. In the copy, change the theme name (`Liquid Mist:`, the first line that is not a comment) to a new one, for example `My Mist:`.
3. Under `modes:` find the twelve `liquid-mist-*` values at the top of the `light:` block and of the `dark:` block. Change them. Every energy, state and base colour follows. Light and dark are separate, so change both blocks.
4. To change one state only, change that role key (for example `state-light-active-color`) to another `var(--liquid-mist-...)` or to a colour.
5. Reload the themes and pick your copy in your Profile.

The four `liquid-mist-device-*` values are for power-flow-card-plus and point at orange, purple, turquoise and blue. Their colours are shown in [docs/colours.md](docs/colours.md).

Good to know:

- Home Assistant makes the `rgb-<key>` triplet of a colour only from a plain hex value. The theme does not use hex values for the role colours, so it sets the triplets itself: `rgb-accent-color`, `rgb-warning-color`, `rgb-error-color`, `rgb-success-color` and `rgb-info-color` (and `rgb-primary-color`). If you change accent, warm, alert or neutral, change the matching triplet in the same block too (for example `"16, 20, 27"` for `#10141b`). Home Assistant uses them for tinted backgrounds.
- You can also override a colour on a single card with card-mod. That is separate from the theme.
- Liquid Home and Liquid Climate cards do not read these variables (they draw their own colours).

Check your values against the contrast numbers in [docs/colours.md](docs/colours.md): the light hues are made for graphics (3:1), not for small text.

## Optional: card-mod

The theme works fully without card-mod. For three popular cards there are small optional snippets for the colours the theme variables cannot reach (a green now line, the default chart series colours, extra device colours). The power-flow-card-plus and apexcharts-card snippets use the `liquid-mist-*` palette. The calendar-card-pro snippet is only a card option (`now_color`), because its event popover cannot be reached by the theme or by card-mod:

- [card-mod/calendar-card-pro.yaml](card-mod/calendar-card-pro.yaml)
- [card-mod/power-flow-card-plus.yaml](card-mod/power-flow-card-plus.yaml)
- [card-mod/apexcharts-card.yaml](card-mod/apexcharts-card.yaml)

Each file is pasted into the card config. The snippets only set colours through CSS custom properties or card options, with values from the theme, and never hide or disable anything. The card-mod ones also come as plain CSS (`card-mod/<card>.css`). The reasoning and the evidence are in [docs/third-party-cards.md](docs/third-party-cards.md).

## Screenshots

| Light | Dark |
| --- | --- |
| ![Light](docs/screenshots/light.png) | ![Dark](docs/screenshots/dark.png) |

Third-party cards with Liquid Mist:

| Light | Dark |
| --- | --- |
| ![Third-party cards, light](docs/screenshots/third-party-light.png) | ![Third-party cards, dark](docs/screenshots/third-party-dark.png) |

## Compatibility

The 1.1 theme was checked live in Home Assistant 2026.11.2, in light and dark mode. The cards were the built-in cards (tile, badges, entities, thermostat, history graph, markdown, sensor), calendar-card-pro 7.0.0, power-flow-card-plus 0.6.1 (grid, solar, battery and four individual devices) and apexcharts-card 3.0.0 (eight series, with the `color_list` of the snippet). The card-mod snippets were again checked by injecting their CSS into the card shadow root, not with card-mod itself. The screenshots in `docs/screenshots` are from that run. The Home Assistant energy dashboard itself was not opened. The minimum is 2025.1.0. Older versions ignore variables they do not know, so the theme still loads, but the frame variables (`ha-card-*`, `ha-badge-*`) may have no effect there.

## Colours

The palette has eight colours, set per mode: ink (accent), slate (neutral), amber (warm), red (alert), blue, orange, purple and turquoise. Every value, with its contrast, is in [docs/colours.md](docs/colours.md), and every variable is in [docs/variables.md](docs/variables.md).

Contrast is the WCAG 2 ratio, measured on the card glass: the card background laid over the plain page colour, without rounding. An icon is also measured on its tile circle (the colour at 20 % over the glass). The method is written out in [docs/colours.md](docs/colours.md).

- Normal text: 16.85:1 in light mode and 17.21:1 in dark mode. Secondary text: 5.00:1 in light mode and 10.12:1 in dark mode.
- Light mode, colours on the glass: slate 4.35, amber 4.59, red 4.41, blue 4.30, orange 6.30, purple 4.20, turquoise 4.23. Every palette colour is at least 3:1, the limit for graphics and icons.
- Dark mode, colours on the glass (ink excepted): from 6.73 (red) to 13.49 (slate).
- On the tile circle the light colours (ink excepted) measure from 3.25 (red) to 4.65 (orange).

The light hues are for graphics (lines, rings, icons and fills), not for small text. Some cards do draw small text in these colours: power-flow-card-plus draws its flow values (for example "100 W" on the grid ring and the battery values) in the energy colours, and the Home Assistant thermostat card draws its action label (for example "Cooling") in the state colour. In light mode blue (4.30), purple (4.20), turquoise (4.23), slate (4.35) and red (4.41) stay above 3:1 but below the 4.5:1 that WCAG asks for small text. Amber (4.59) and orange (6.30) pass 4.5:1. The energy dashboard itself was not opened (see Compatibility), so what it draws as text in these colours is not verified.

The numbers of version 1.0 (17.55, 5.07, 4.27 and so on) were measured on the glass over the coloured gradient. Version 1.1 uses the plain method above everywhere, so the numbers differ a little.

## Checks

`python3 scripts/validate.py` (needs PyYAML) compares every theme value with the expected Mist value, both as written and after following the `var()` references, and checks that every `var()` names a key that exists in that mode. It checks that dark mode keeps its 1.0 colours (except the media player), that the `rgb-*` triplets match their colours, and that every palette colour is at least 3:1 on the card glass. It rejects colour notations other than hex and rgb(a), duplicate keys and unknown `var(--x)` names in the card-mod snippets, and checks `hacs.json` and the dash rule. It checks that the contrast numbers in the README Colours section are computed values, and that the card-mod snippets map the device variables and the `color_list` in the documented order. It also fails when `docs/variables.md` or `docs/colours.md` differs from what it would generate. `python3 scripts/validate.py --write-docs` rewrites both.

## License

MIT, see [LICENSE](LICENSE).
