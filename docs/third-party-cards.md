# Third-party cards

Liquid Mist works fully without card-mod. This page lists what three popular cards draw that the theme variables do not reach, with the evidence found in the released bundles, and what the optional snippets in `card-mod/` change.

Checked against calendar-card-pro 7.0.0, power-flow-card-plus 0.6.1 and apexcharts-card 3.0.0. Liquid Mist 1.1 was checked live in Home Assistant 2026.11.2, in light and dark mode.

Rules for every snippet: only colour, background and border values set through CSS custom properties, and only values that resolve to Liquid Mist theme variables (`var(--primary-text-color)` and friends). Nothing is hidden, resized or disabled. Tooltips, toolbar and zoom menus, clicks, flow line animations and event links keep working. Each card has a `.yaml` snippet (paste into the card config) and a `.css` file with exactly the CSS inside it.

## calendar-card-pro

Reads from the theme (nothing to do): `--primary-text-color`, `--secondary-text-color`, `--divider-color`, `--card-background-color` (through `--calendar-card-background-color`), `--primary-color` (accent, today indicator), `--success-color`, `--error-color`.

Not reached by the theme:

| What | Evidence in the bundle | Effect |
| --- | --- | --- |
| Now line, now dot and the colour of the running event time | default config `now_color:"#34d399"`, written onto the host as `"--calendar-card-now-color":t.now_color`, and the fallback `var(--calendar-card-now-color, #34d399)` | A green outside the Mist palette |
| Event popover (a `dialog`) | `.light {--pop-bg: rgba(246, 246, 246, 0.82); --pop-edge: rgba(0, 0, 0, 0.12); --text: rgba(0, 0, 0, 0.86); --dim-text: rgba(0, 0, 0, 0.62); --accent-ink: rgba(0, 0, 0, 0.86); --danger: #ff3b30}` and the matching `.dark` block with `#ff453a`; the dialog gets class `light` or `dark` from `t.dark` | Not reachable by the theme or by card-level card-mod (rendered by HA's dialog manager outside the card); it keeps the card's own popover look; no functionality affected |

What the snippet changes:

- `now_color: var(--primary-text-color)` (a normal card config option, no card-mod): the now line follows the Mist text colour. Only this option works: the card writes `--calendar-card-now-color` as an inline style on its `ha-card`, so a card-mod rule for that variable has no effect. Verified live.
- Nothing else. The event popover is a separate element (`calendar-card-pro-event-popover`) that Home Assistant's dialog manager renders in the home-assistant shadow root, outside the card, so a card-level card-mod rule such as `dialog.light, dialog.dark` matches nothing (verified live). There is therefore no `.css` file for this card.

## power-flow-card-plus

Reads from the theme (nothing to do): `--energy-solar-color`, `--energy-grid-consumption-color`, `--energy-grid-return-color`, `--energy-battery-in-color`, `--energy-battery-out-color`, `--energy-non-fossil-color`, `--primary-text-color`, `--secondary-text-color`, `--warning-color`, `--info-color`, `--primary-color`. The bundle shows `var(--energy-grid-consumption-color, #488fc2)`, `var(--energy-solar-color, #ff9800)` and so on: the hex part is only a fallback, so the theme wins.

Not reached by the theme:

| What | Evidence in the bundle | Effect |
| --- | --- | --- |
| The four individual (extra device) colours | `:host{--individual-left-bottom-color:#d0cc5b; --individual-left-top-color:#964cb5; --individual-right-top-color:#b54c9d; --individual-right-bottom-color:#5bd0cc}` and the list `[#d0cc5b,#964cb5,#b54c9d,#5bd0cc]` | Yellow, purple, magenta and cyan icons and rings |
| Auxiliary entity | `Oi="#a1887f"`, written as `--auxiliary-color` | A brown outside the palette |
| Greyed out (unused) flow lines | `--greyed-out--line-color:#bdbdbd` | A fixed light grey that is visible on dark glass |

What the snippet changes: on `ha-card` it sets the four individual colours and their `--icon-individual-*` twins to the theme device variables `--liquid-mist-device-1` to `--liquid-mist-device-4` (by default orange, purple, turquoise and blue, in the order of the card's own list: left bottom, left top, right top, right bottom), `--auxiliary-color` and its icon to `--energy-non-fossil-color`, and the greyed out lines to `--disabled-text-color`. The `--icon-individual-*` and `--icon-auxiliary-color` variables are set as well because the card resolves them on its host from the host values, so setting only the base variable would not reach the icons.

Small text: power-flow-card-plus draws its flow values (for example "100 W" on the grid ring and the battery values) as small text in the energy colours. In light mode blue (4.30), purple (4.20), turquoise (4.23), slate (4.35) and red (4.41) stay above 3:1 but below the 4.5:1 that WCAG asks for small text. Amber (4.59) and orange (6.30) pass 4.5:1. See docs/colours.md.

Note: the four devices are distinct in light mode and in dark mode. To change one, change its `--liquid-mist-device-*` value in the theme (see Tune the colours in the README). The animated flow dots and lines are not touched. Instead of card-mod you can also give each device its own `color:` in the card config.

## apexcharts-card

apexcharts-card 3.0.0 already maps its tooltip, axis tooltips, menu and toolbar to Home Assistant variables, so those follow the theme: `.apexcharts-tooltip.apexcharts-theme-light {--apx-tt-bg: var(--card-background-color); --apx-tt-border: var(--divider-color); --apx-tt-color: var(--primary-text-color)}`, `.apexcharts-menu {--apx-menu-bg: var(--card-background-color); ...}`, `.apexcharts-xaxistooltip, .apexcharts-yaxistooltip {--apx-axt-bg: var(--card-background-color)}`, `--apx-toolbar-bg: transparent`.

Not reached by the theme:

| What | Evidence in the bundle | Effect |
| --- | --- | --- |
| Series palette | `Si=["var(--accent-color)","#3498db","#e74c3c","#9b59b6","#f1c40f","#2ecc71",...]`, used as `e.color_list\|\|Si` | Series after the first use bright colours outside Mist |
| Keyboard focus ring | `--apexcharts-focus-color: #008FFB`, dark `#FFD500` | A blue or yellow ring |
| Dark tooltip and toolbar (only when a chart sets `theme.mode: dark`) | `.apexcharts-tooltip.apexcharts-theme-dark{--apx-tt-bg: #1c1c1f; ...}` and `.apexcharts-theme-dark .apexcharts-toolbar{--apx-toolbar-bg: rgba(28, 28, 31, .82)}` | Near black boxes |
| Measure tool colours | `--apx-measure-up: #16a34a; --apx-measure-down: #dc2626; --apx-measure-neutral: #64748b; --apx-measure-guide: #94a3b8` | A green outside the palette |
| Ink card (annotation card) | `--apx-ink-card-bg: #ffffff; --apx-ink-card-fg: #1e293b; --apx-ink-card-accent: #6366f1` | White card with an indigo accent |
| Wheel hint | `--apx-wheel-hint-bg: rgba(28, 28, 31, .82); --apx-wheel-hint-fg: #fff` | Near black box |

What the snippet changes:

- `color_list` (a normal card option, no card-mod): the eight palette colours in this order: accent, blue, orange, turquoise, purple, amber, neutral, red. The order keeps neighbouring series apart: amber sits far from orange, and red comes last, because red reads as an alarm. Two pairs stay close in hue: orange and amber in light mode, and accent (ink) and neutral (slate) in dark mode. If two such series cross often, give one of them a `stroke_dash`. For more than eight series, give each extra series a distinct `stroke_dash` (or a different `type`) so it can be told apart.
- The card-mod CSS sets the custom properties listed above to theme variables. The selector `.apexcharts-canvas.apexcharts-canvas` is repeated on purpose, to beat the dark focus colour rule. The wheel hint has a second selector with `.apexcharts-theme-dark` because the card ships `.apexcharts-theme-dark .apexcharts-wheel-hint span`, which is more specific than the plain one. Only custom properties are set, so tooltips, the toolbar, zoom, pan and the menu keep their behaviour.

## Not changed on purpose

- Neutral washes drawn from `rgba(128, 128, 128, x)` in calendar-card-pro (hover and press states) are mid grey and read well on both modes.
- Shadows of the third-party popovers.
- The calendar-card-pro event popover (see above): it keeps the card's own popover look and no functionality is affected.
- Anything the cards take from the theme already.

Liquid Mist 1.1 was checked live in Home Assistant 2026.11.2 (light and dark) with the built-in cards, calendar-card-pro 7.0.0, power-flow-card-plus 0.6.1 (grid, solar, battery and four individual devices) and apexcharts-card 3.0.0 (eight series with the `color_list` of the snippet). The card-mod snippets were again checked by injecting their CSS into the card shadow roots, not with card-mod itself. The screenshots in `docs/screenshots` are from that run. The Home Assistant energy dashboard itself was not opened.
