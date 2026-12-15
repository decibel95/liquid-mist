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
2. Add `https://github.com/OWNER/liquid-mist` <!-- OWNER is replaced with the real GitHub account when the repository is published -->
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
- Switches: the on state of every Home Assistant switch (entity rows, dialogs) uses the Mist primary (near black in light mode, near white in dark mode) instead of the Home Assistant blue. The theme sets the `ha-switch-checked-*` variables for this.
- All 86 state colours of Home Assistant (lights, locks, alarms, climate, batteries, weather and the rest), plus `state-climate-heat_cool-color` as an alias of the heat-cool colour.
- The energy dashboard colours (solar, grid, battery, gas, heat, water and non-fossil).

Most of it is neutral on purpose: states that are on or fine use one slate, warnings use amber and problems use red. Climate modes keep their own hue in dark mode.

Every variable with its light and dark value is listed in [docs/variables.md](docs/variables.md).

## What it does not change

- Liquid Home and Liquid Climate cards draw their own glass on their own host and do not use `ha-card`, so they never get a second glass layer from this theme.
- The theme does not set any `--lc-*` variable. Those belong to the cards.
- Third-party cards read the theme variables they know. What they colour by themselves is described in [docs/third-party-cards.md](docs/third-party-cards.md).

### About the font

`Liquid Inter` is only available after a Liquid Home or Liquid Climate bundle has loaded on the dashboard. Until then (and on dashboards without those cards) the stack falls back to `Inter` if it is installed, otherwise to the system font.

## Optional: card-mod

The theme works fully without card-mod. For three popular cards there are small optional snippets for the colours the theme variables cannot reach (a green now line, the default chart series colours, extra device colours). The calendar-card-pro snippet is only a card option (`now_color`), because its event popover cannot be reached by the theme or by card-mod:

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

The theme was tested live in Home Assistant 2026.11.2, in light and dark mode, with the built-in cards, calendar-card-pro 7.0.0, power-flow-card-plus 0.6.1, apexcharts-card 3.0.0 and the Liquid Home and Liquid Climate cards. The card-mod snippets were checked by injecting their CSS into the card shadow root, not with card-mod itself. The minimum is 2025.1.0. Older versions ignore variables they do not know, so the theme still loads, but the frame variables (`ha-card-*`, `ha-badge-*`) may have no effect there.

## Colours

The colours are the Liquid palette: slate `#64748b` (light) and `#d5dce6` (dark) for normal states, amber and red for warnings and problems, and the climate hues in dark mode. Contrast was measured on the card glass (the card surface, not the page background): normal text is 17.55:1 in light and 17.15:1 in dark, secondary text 5.07:1 in light and 10.06:1 in dark. The Home Assistant state glyphs (icons, so the 3:1 non-text threshold applies) on the glass are light slate 4.27, amber 4.51 and red 4.34. In dark mode they are 6.5 to 13.04. See [docs/variables.md](docs/variables.md) for every value.

## Checks

`python3 scripts/validate.py` (needs PyYAML) compares every theme value with the expected Mist value, rejects colour notations other than hex and rgb(a), duplicate keys and unknown `var(--x)` names in the card-mod snippets, and checks `hacs.json` and the dash rule. `python3 scripts/validate.py --write-docs` rewrites `docs/variables.md`.

## License

MIT, see [LICENSE](LICENSE).
