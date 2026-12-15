#!/usr/bin/env python3
"""Validate the Liquid Mist theme repository.

Usage:
  python3 scripts/validate.py                 check everything
  python3 scripts/validate.py --screenshots   also require the README screenshots
  python3 scripts/validate.py --write-docs    regenerate docs/variables.md, then check
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
THEME_FILE = ROOT / "themes" / "liquid-mist.yaml"
HACS_FILE = ROOT / "hacs.json"
VARIABLES_DOC = ROOT / "docs" / "variables.md"
SCREENSHOTS = [
    "docs/screenshots/light.png",
    "docs/screenshots/dark.png",
    "docs/screenshots/third-party-light.png",
    "docs/screenshots/third-party-dark.png",
]

# The 86 state colour variables of Home Assistant (color.globals.ts), plus one alias.
STATE_VARS = [
    'state-active-color', 'state-alarm_control_panel-armed_away-color',
    'state-alarm_control_panel-armed_custom_bypass-color', 'state-alarm_control_panel-armed_home-color',
    'state-alarm_control_panel-armed_night-color', 'state-alarm_control_panel-armed_vacation-color',
    'state-alarm_control_panel-arming-color', 'state-alarm_control_panel-disarming-color',
    'state-alarm_control_panel-pending-color', 'state-alarm_control_panel-triggered-color',
    'state-alert-off-color', 'state-alert-on-color', 'state-binary_sensor-active-color',
    'state-binary_sensor-battery-on-color', 'state-binary_sensor-carbon_monoxide-on-color',
    'state-binary_sensor-gas-on-color', 'state-binary_sensor-glass_break-on-color',
    'state-binary_sensor-heat-on-color', 'state-binary_sensor-lock-on-color',
    'state-binary_sensor-moisture-on-color', 'state-binary_sensor-problem-on-color',
    'state-binary_sensor-safety-on-color', 'state-binary_sensor-smoke-on-color',
    'state-binary_sensor-sound-on-color', 'state-binary_sensor-tamper-on-color', 'state-climate-auto-color',
    'state-climate-cool-color', 'state-climate-dry-color', 'state-climate-fan_only-color',
    'state-climate-heat-color', 'state-climate-heat-cool-color', 'state-cover-active-color',
    'state-device_tracker-active-color', 'state-device_tracker-home-color', 'state-fan-active-color',
    'state-humidifier-on-color', 'state-icon-color', 'state-icon-error-color', 'state-inactive-color',
    'state-lawn_mower-active-color', 'state-lawn_mower-error-color', 'state-light-active-color',
    'state-lock-jammed-color', 'state-lock-locked-color', 'state-lock-locking-color',
    'state-lock-open-color', 'state-lock-opening-color', 'state-lock-unlocked-color',
    'state-lock-unlocking-color', 'state-media_player-active-color', 'state-person-active-color',
    'state-person-home-color', 'state-plant-active-color', 'state-sensor-battery-high-color',
    'state-sensor-battery-low-color', 'state-sensor-battery-medium-color', 'state-siren-active-color',
    'state-sun-above_horizon-color', 'state-sun-below_horizon-color', 'state-switch-active-color',
    'state-unavailable-color', 'state-update-active-color', 'state-vacuum-active-color',
    'state-vacuum-error-color', 'state-valve-active-color', 'state-water_heater-eco-color',
    'state-water_heater-electric-color', 'state-water_heater-gas-color',
    'state-water_heater-heat_pump-color', 'state-water_heater-high_demand-color',
    'state-water_heater-performance-color', 'state-weather-clear_night-color', 'state-weather-cloudy-color',
    'state-weather-exceptional-color', 'state-weather-fog-color', 'state-weather-hail-color',
    'state-weather-lightning-color', 'state-weather-lightning_rainy-color',
    'state-weather-partlycloudy-color', 'state-weather-pouring-color', 'state-weather-rainy-color',
    'state-weather-snowy-color', 'state-weather-snowy_rainy-color', 'state-weather-sunny-color',
    'state-weather-windy-color', 'state-weather-windy_variant-color',
]
ALIAS_VARS = ["state-climate-heat_cool-color"]
ENERGY_VARS = [
    "energy-solar-color", "energy-grid-consumption-color", "energy-grid-return-color",
    "energy-battery-in-color", "energy-battery-out-color", "energy-non-fossil-color",
    "energy-gas-color", "energy-heat-color", "energy-water-color",
]
SWITCH_VARS = [
    "ha-switch-checked-background-color", "ha-switch-checked-border-color",
    "ha-switch-checked-thumb-background-color", "ha-switch-checked-thumb-border-color",
]
OTHER_VARS = [
    "lovelace-background", "ha-card-background", "ha-card-backdrop-filter", "ha-card-border-color",
    "ha-card-border-width", "ha-card-border-radius", "ha-badge-border-radius", "ha-card-box-shadow",
    "card-background-color", "primary-background-color", "secondary-background-color",
    "rgb-card-background-color", "ha-font-family-body", "ha-font-family-heading", "primary-color",
    "accent-color", "rgb-primary-color", "text-primary-color", "primary-text-color",
    "rgb-primary-text-color", "secondary-text-color", "disabled-text-color", "divider-color",
    "error-color", "warning-color", "success-color", "info-color",
]
# Every colour literal (normalised: lower case, no spaces) the theme may contain.
ALLOWED_COLOURS = {
    '#0b0e14', '#10141b', '#121318', '#40d3c8', '#5ab0ff', '#64748b', '#a99cff', '#b45309', '#d5dce6',
    '#dc2626', '#e7e9ee', '#e9edf5', '#f4f6fa', '#f87171', '#f9f9fb', '#facc15', '#ff9447', '#ffffff',
    'rgba(0,0,0,.1)', 'rgba(0,0,0,.6)', 'rgba(16,20,27,.5)', 'rgba(16,20,27,.62)', 'rgba(169,156,255,.06)',
    'rgba(169,156,255,0)', 'rgba(18,20,26,.78)', 'rgba(235,240,248,.78)', 'rgba(244,246,250,.5)',
    'rgba(248,113,113,.08)', 'rgba(248,113,113,0)', 'rgba(248,249,252,.72)', 'rgba(250,204,21,.06)',
    'rgba(250,204,21,.08)', 'rgba(250,204,21,0)', 'rgba(255,148,71,.06)', 'rgba(255,148,71,0)',
    'rgba(255,255,255,.09)', 'rgba(255,255,255,.12)', 'rgba(255,255,255,.22)', 'rgba(255,255,255,.7)',
    'rgba(64,211,200,.08)', 'rgba(64,211,200,.10)', 'rgba(64,211,200,0)', 'rgba(90,176,255,.10)',
    'rgba(90,176,255,.12)', 'rgba(90,176,255,0)',
}

# The exact Mist value of every variable: key -> value (same in both modes) or (light, dark).
# Generated from the Liquid Mist design values (mist_vars.py, b_mist.py) plus the switch variables.
EXPECTED = {'lovelace-background': ('radial-gradient(ellipse 70% 55% at 12% 8%,rgba(90,176,255,.10),rgba(90,176,255,0) '
                         '70%),radial-gradient(ellipse 60% 50% at 88% '
                         '34%,rgba(255,148,71,.06),rgba(255,148,71,0) 70%),radial-gradient(ellipse 60% 50% '
                         'at 88% 34%,rgba(250,204,21,.08),rgba(250,204,21,0) 70%),radial-gradient(ellipse '
                         '70% 50% at 30% 96%,rgba(64,211,200,.08),rgba(64,211,200,0) '
                         '70%),radial-gradient(ellipse 70% 50% at 30% '
                         '96%,rgba(250,204,21,.06),rgba(250,204,21,0) 70%),#e7e9ee',
                         'radial-gradient(ellipse 70% 55% at 12% 8%,rgba(90,176,255,.12),rgba(90,176,255,0) '
                         '70%),radial-gradient(ellipse 60% 50% at 88% '
                         '34%,rgba(248,113,113,.08),rgba(248,113,113,0) 70%),radial-gradient(ellipse 60% 50% '
                         'at 88% 34%,rgba(169,156,255,.06),rgba(169,156,255,0) 70%),radial-gradient(ellipse '
                         '70% 50% at 30% 96%,rgba(64,211,200,.10),rgba(64,211,200,0) 70%),#0b0e14'),
 'ha-card-background': ('rgba(248,249,252,.72)', 'rgba(18,20,26,.78)'),
 'ha-card-backdrop-filter': 'blur(30px) saturate(170%)',
 'ha-card-border-color': ('rgba(0,0,0,.1)', 'rgba(255,255,255,.12)'),
 'ha-card-border-width': '1px',
 'ha-card-border-radius': '26px',
 'ha-badge-border-radius': '18px',
 'ha-card-box-shadow': ('inset 0 1px 0 rgba(255,255,255,.7), 0 20px 40px -20px rgba(0,0,0,.6)',
                        'inset 0 1px 0 rgba(255,255,255,.22), 0 20px 40px -20px rgba(0,0,0,.6)'),
 'card-background-color': ('#f9f9fb', '#121318'),
 'primary-background-color': ('#e7e9ee', '#0b0e14'),
 'secondary-background-color': ('#f9f9fb', '#121318'),
 'rgb-card-background-color': ('249, 249, 251', '18, 19, 24'),
 'ha-font-family-body': "'Liquid Inter', 'Inter', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif",
 'ha-font-family-heading': "'Liquid Inter', 'Inter', system-ui, -apple-system, 'Segoe UI', Roboto, "
                           'sans-serif',
 'primary-color': ('#10141b', '#e9edf5'),
 'accent-color': ('#10141b', '#e9edf5'),
 'rgb-primary-color': ('16, 20, 27', '233, 237, 245'),
 'text-primary-color': ('#ffffff', '#10141b'),
 'primary-text-color': ('#10141b', '#f4f6fa'),
 'rgb-primary-text-color': ('16, 20, 27', '244, 246, 250'),
 'secondary-text-color': ('rgba(16,20,27,.62)', 'rgba(235,240,248,.78)'),
 'disabled-text-color': ('rgba(16,20,27,.5)', 'rgba(244,246,250,.5)'),
 'divider-color': ('rgba(0,0,0,.1)', 'rgba(255,255,255,.09)'),
 'error-color': ('#dc2626', '#f87171'),
 'warning-color': ('#b45309', '#facc15'),
 'success-color': ('#64748b', '#d5dce6'),
 'info-color': ('#64748b', '#d5dce6'),
 'energy-solar-color': ('#b45309', '#facc15'),
 'energy-grid-consumption-color': ('#64748b', '#5ab0ff'),
 'energy-grid-return-color': ('#64748b', '#a99cff'),
 'energy-battery-in-color': ('#64748b', '#40d3c8'),
 'energy-battery-out-color': ('#64748b', '#40d3c8'),
 'energy-non-fossil-color': ('#64748b', '#d5dce6'),
 'energy-gas-color': ('#64748b', '#ff9447'),
 'energy-heat-color': ('#64748b', '#ff9447'),
 'energy-water-color': ('#64748b', '#5ab0ff'),
 'state-active-color': ('#64748b', '#d5dce6'),
 'state-alarm_control_panel-armed_away-color': ('#64748b', '#d5dce6'),
 'state-alarm_control_panel-armed_custom_bypass-color': ('#64748b', '#d5dce6'),
 'state-alarm_control_panel-armed_home-color': ('#64748b', '#d5dce6'),
 'state-alarm_control_panel-armed_night-color': ('#64748b', '#d5dce6'),
 'state-alarm_control_panel-armed_vacation-color': ('#64748b', '#d5dce6'),
 'state-alarm_control_panel-arming-color': ('#b45309', '#facc15'),
 'state-alarm_control_panel-disarming-color': ('#b45309', '#facc15'),
 'state-alarm_control_panel-pending-color': ('#b45309', '#facc15'),
 'state-alarm_control_panel-triggered-color': ('#dc2626', '#f87171'),
 'state-alert-off-color': ('#b45309', '#facc15'),
 'state-alert-on-color': ('#dc2626', '#f87171'),
 'state-binary_sensor-active-color': ('#64748b', '#d5dce6'),
 'state-binary_sensor-battery-on-color': ('#dc2626', '#f87171'),
 'state-binary_sensor-carbon_monoxide-on-color': ('#dc2626', '#f87171'),
 'state-binary_sensor-gas-on-color': ('#dc2626', '#f87171'),
 'state-binary_sensor-glass_break-on-color': ('#dc2626', '#f87171'),
 'state-binary_sensor-heat-on-color': ('#dc2626', '#f87171'),
 'state-binary_sensor-lock-on-color': ('#b45309', '#facc15'),
 'state-binary_sensor-moisture-on-color': ('#dc2626', '#f87171'),
 'state-binary_sensor-problem-on-color': ('#dc2626', '#f87171'),
 'state-binary_sensor-safety-on-color': ('#dc2626', '#f87171'),
 'state-binary_sensor-smoke-on-color': ('#dc2626', '#f87171'),
 'state-binary_sensor-sound-on-color': ('#dc2626', '#f87171'),
 'state-binary_sensor-tamper-on-color': ('#dc2626', '#f87171'),
 'state-climate-auto-color': ('#64748b', '#a99cff'),
 'state-climate-cool-color': ('#64748b', '#5ab0ff'),
 'state-climate-dry-color': ('#64748b', '#40d3c8'),
 'state-climate-fan_only-color': ('#64748b', '#d5dce6'),
 'state-climate-heat-color': ('#64748b', '#ff9447'),
 'state-climate-heat-cool-color': ('#64748b', '#a99cff'),
 'state-cover-active-color': ('#64748b', '#d5dce6'),
 'state-device_tracker-active-color': ('#64748b', '#d5dce6'),
 'state-device_tracker-home-color': ('#64748b', '#d5dce6'),
 'state-fan-active-color': ('#64748b', '#d5dce6'),
 'state-humidifier-on-color': ('#64748b', '#d5dce6'),
 'state-icon-color': ('rgba(16,20,27,.62)', 'rgba(235,240,248,.78)'),
 'state-icon-error-color': ('#dc2626', '#f87171'),
 'state-inactive-color': ('rgba(16,20,27,.62)', 'rgba(235,240,248,.78)'),
 'state-lawn_mower-active-color': ('#64748b', '#d5dce6'),
 'state-lawn_mower-error-color': ('#dc2626', '#f87171'),
 'state-light-active-color': ('#b45309', '#facc15'),
 'state-lock-jammed-color': ('#dc2626', '#f87171'),
 'state-lock-locked-color': ('#64748b', '#d5dce6'),
 'state-lock-locking-color': ('#64748b', '#d5dce6'),
 'state-lock-open-color': ('#b45309', '#facc15'),
 'state-lock-opening-color': ('#64748b', '#d5dce6'),
 'state-lock-unlocked-color': ('#b45309', '#facc15'),
 'state-lock-unlocking-color': ('#64748b', '#d5dce6'),
 'state-media_player-active-color': ('#64748b', '#d5dce6'),
 'state-person-active-color': ('#64748b', '#d5dce6'),
 'state-person-home-color': ('#64748b', '#d5dce6'),
 'state-plant-active-color': ('#dc2626', '#f87171'),
 'state-sensor-battery-high-color': ('#64748b', '#d5dce6'),
 'state-sensor-battery-low-color': ('#dc2626', '#f87171'),
 'state-sensor-battery-medium-color': ('#b45309', '#facc15'),
 'state-siren-active-color': ('#dc2626', '#f87171'),
 'state-sun-above_horizon-color': ('#64748b', '#d5dce6'),
 'state-sun-below_horizon-color': ('#64748b', '#d5dce6'),
 'state-switch-active-color': ('#64748b', '#d5dce6'),
 'state-unavailable-color': ('rgba(16,20,27,.5)', 'rgba(244,246,250,.5)'),
 'state-update-active-color': ('#64748b', '#d5dce6'),
 'state-vacuum-active-color': ('#64748b', '#d5dce6'),
 'state-vacuum-error-color': ('#dc2626', '#f87171'),
 'state-valve-active-color': ('#64748b', '#d5dce6'),
 'state-water_heater-eco-color': ('#64748b', '#d5dce6'),
 'state-water_heater-electric-color': ('#64748b', '#d5dce6'),
 'state-water_heater-gas-color': ('#64748b', '#d5dce6'),
 'state-water_heater-heat_pump-color': ('#64748b', '#d5dce6'),
 'state-water_heater-high_demand-color': ('#64748b', '#d5dce6'),
 'state-water_heater-performance-color': ('#64748b', '#d5dce6'),
 'state-weather-clear_night-color': ('#64748b', '#d5dce6'),
 'state-weather-cloudy-color': ('#64748b', '#d5dce6'),
 'state-weather-exceptional-color': ('#dc2626', '#f87171'),
 'state-weather-fog-color': ('#64748b', '#d5dce6'),
 'state-weather-hail-color': ('#64748b', '#d5dce6'),
 'state-weather-lightning-color': ('#64748b', '#d5dce6'),
 'state-weather-lightning_rainy-color': ('#64748b', '#d5dce6'),
 'state-weather-partlycloudy-color': ('#64748b', '#d5dce6'),
 'state-weather-pouring-color': ('#64748b', '#d5dce6'),
 'state-weather-rainy-color': ('#64748b', '#d5dce6'),
 'state-weather-snowy-color': ('#64748b', '#d5dce6'),
 'state-weather-snowy_rainy-color': ('#64748b', '#d5dce6'),
 'state-weather-sunny-color': ('#64748b', '#d5dce6'),
 'state-weather-windy-color': ('#64748b', '#d5dce6'),
 'state-weather-windy_variant-color': ('#64748b', '#d5dce6'),
 'state-climate-heat_cool-color': ('#64748b', '#a99cff'),
 'ha-switch-checked-background-color': 'var(--primary-color)',
 'ha-switch-checked-border-color': 'var(--primary-color)',
 'ha-switch-checked-thumb-background-color': 'var(--text-primary-color)',
 'ha-switch-checked-thumb-border-color': 'var(--text-primary-color)'}

# Home Assistant variables the card-mod snippets may reference besides the ones the theme sets.
HA_VARS = {"ha-card-border-radius", "ha-card-border-width", "ha-font-family-body", "ha-font-family-heading",
           "mdc-theme-primary", "mdc-theme-on-primary", "paper-font-body1_-_font-family"}

# Colour notations that are not allowed (only #hex and rgb()/rgba() are).
BAD_COLOUR_FUNCS = re.compile(r"\b(hsla?|hwb|lab|lch|oklab|oklch|color|color-mix|light-dark|device-cmyk)\(", re.I)
NAMED_COLOURS = set("""aliceblue antiquewhite aqua aquamarine azure beige bisque black blanchedalmond blue blueviolet brown
burlywood cadetblue chartreuse chocolate coral cornflowerblue cornsilk crimson cyan darkblue darkcyan darkgoldenrod
darkgray darkgreen darkgrey darkkhaki darkmagenta darkolivegreen darkorange darkorchid darkred darksalmon darkseagreen
darkslateblue darkslategray darkslategrey darkturquoise darkviolet deeppink deepskyblue dimgray dimgrey dodgerblue
firebrick floralwhite forestgreen fuchsia gainsboro ghostwhite gold goldenrod gray green greenyellow grey honeydew
hotpink indianred indigo ivory khaki lavender lavenderblush lawngreen lemonchiffon lightblue lightcoral lightcyan
lightgoldenrodyellow lightgray lightgreen lightgrey lightpink lightsalmon lightseagreen lightskyblue lightslategray
lightslategrey lightsteelblue lightyellow lime limegreen linen magenta maroon mediumaquamarine mediumblue mediumorchid
mediumpurple mediumseagreen mediumslateblue mediumspringgreen mediumturquoise mediumvioletred midnightblue mintcream
mistyrose moccasin navajowhite navy oldlace olive olivedrab orange orangered orchid palegoldenrod palegreen
paleturquoise palevioletred papayawhip peachpuff peru pink plum powderblue purple rebeccapurple red rosybrown royalblue
saddlebrown salmon sandybrown seagreen seashell sienna silver skyblue slateblue slategray slategrey snow springgreen
steelblue tan teal thistle tomato transparent turquoise violet wheat white whitesmoke yellow yellowgreen
currentcolor canvas canvastext""".split())
FONT_KEYS = {"ha-font-family-body", "ha-font-family-heading"}
VAR_RE = re.compile(r"var\(\s*--([A-Za-z0-9_-]+)")

COLOUR_RE = re.compile(r"#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\)")
DASHES = ("\u2013", "\u2014")
MODES = ("light", "dark")

errors = []


class UniqueKeyLoader(yaml.SafeLoader):
    """SafeLoader that fails on duplicate mapping keys."""

    def construct_mapping(self, node, deep=False):
        seen = set()
        for key_node, _ in node.value:
            key = self.construct_object(key_node, deep=deep)
            if key in seen:
                raise yaml.constructor.ConstructorError(
                    None, None, "duplicate key: %s" % key, key_node.start_mark)
            seen.add(key)
        return super().construct_mapping(node, deep)


def load_yaml(text):
    return yaml.load(text, Loader=UniqueKeyLoader)


def err(msg):
    errors.append(msg)


def norm(colour):
    return re.sub(r"\s+", "", colour.lower())


def load_theme():
    try:
        data = load_yaml(THEME_FILE.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        err("themes/liquid-mist.yaml is not valid YAML: %s" % str(exc).replace("\n", " "))
        return None, None
    if not isinstance(data, dict) or len(data) != 1:
        err("themes/liquid-mist.yaml must contain exactly one theme")
        return None, None
    name, body = next(iter(data.items()))
    if name != "Liquid Mist":
        err('the theme must be named "Liquid Mist", found %r' % name)
    modes = body.get("modes") if isinstance(body, dict) else None
    if not isinstance(modes, dict) or not all(m in modes for m in MODES):
        err("the theme needs modes: light and modes: dark")
        return None, None
    return body, modes


def tracked_files():
    try:
        out = subprocess.run(
            ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
            cwd=ROOT, capture_output=True, text=True, check=True,
        ).stdout.split("\n")
        files = [ROOT / p for p in out if p]
    except (OSError, subprocess.CalledProcessError):
        files = [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]
    return [p for p in files if p.is_file()]


def effective(body, modes, mode):
    merged = {k: v for k, v in body.items() if k != "modes"}
    merged.update(modes[mode])
    return merged


def table_rows(body, modes):
    keys = [k for k in body if k != "modes"]
    for mode in MODES:
        keys += [k for k in modes[mode] if k not in keys]
    light, dark = effective(body, modes, "light"), effective(body, modes, "dark")
    return [(k, light.get(k, ""), dark.get(k, "")) for k in keys]


def write_docs(body, modes):
    rows = table_rows(body, modes)
    lines = [
        "# Variables",
        "",
        "Every variable Liquid Mist sets, with its light and dark value. "
        "This file is generated: run `python3 scripts/validate.py --write-docs`.",
        "",
        "| Variable | Light | Dark |",
        "| --- | --- | --- |",
    ]
    for k, lv, dv in rows:
        cell = lambda v: "`%s`" % str(v).replace("|", "\\|")
        lines.append("| `--%s` | %s | %s |" % (k, cell(lv), cell(dv)))
    lines.append("")
    VARIABLES_DOC.write_text("\n".join(lines), encoding="utf-8")


def main():
    args = set(sys.argv[1:])
    body, modes = load_theme()
    if body is None:
        return finish(0, 0)
    if "--write-docs" in args:
        write_docs(body, modes)

    required = STATE_VARS + ALIAS_VARS + ENERGY_VARS + OTHER_VARS + SWITCH_VARS
    if len(STATE_VARS) != 86:
        err("script lists %d state variables, expected 86" % len(STATE_VARS))
    for mode in MODES:
        eff = effective(body, modes, mode)
        for key in required:
            if key not in eff:
                err("missing in %s mode: %s" % (mode, key))
            elif not isinstance(eff[key], str) or not eff[key].strip():
                err("empty value in %s mode: %s" % (mode, key))
        for key in eff:
            if key.startswith("--"):
                err("variable names must not start with --: %s" % key)
        for key, want in EXPECTED.items():
            want = want if isinstance(want, str) else want[MODES.index(mode)]
            if key in eff and eff[key] != want:
                err("unexpected value in %s mode: %s is %r, expected %r" % (mode, key, eff[key], want))
        for key in eff:
            if key not in EXPECTED:
                err("unexpected variable in %s mode: %s" % (mode, key))
            elif not isinstance(eff[key], str):
                err("value must be a string in %s mode: %s" % (mode, key))
        for key, value in eff.items():
            if isinstance(value, str) and key not in FONT_KEYS:
                if BAD_COLOUR_FUNCS.search(value):
                    err("colour notation not allowed in %s mode (use #hex or rgb/rgba): %s: %s" % (mode, key, value))
                for word in re.findall(r"(?<![#\w-])[A-Za-z][A-Za-z-]*(?![\w(-])", re.sub(r"var\([^)]*\)", "", value)):
                    if word.lower() in NAMED_COLOURS:
                        err("named colour not allowed in %s mode (use #hex or rgb/rgba): %s: %s" % (mode, key, value))
        if eff.get("state-climate-heat_cool-color") != eff.get("state-climate-heat-cool-color"):
            err("state-climate-heat_cool-color must equal state-climate-heat-cool-color (%s)" % mode)

    theme_text = THEME_FILE.read_text(encoding="utf-8")
    colours = {norm(c) for c in COLOUR_RE.findall(theme_text)}
    for c in sorted(colours - ALLOWED_COLOURS):
        err("colour not in the allowed Mist set: %s" % c)

    if VARIABLES_DOC.exists():
        keys_doc = {r[0] for r in re.findall(r"^\| `--([^`]+)` \| (.*)$", VARIABLES_DOC.read_text(encoding="utf-8"), re.M)}
        missing = {k for k, _, _ in table_rows(body, modes)} - keys_doc
        if missing:
            err("docs/variables.md is out of date (run --write-docs): %s" % ", ".join(sorted(missing)[:3]))
    else:
        err("docs/variables.md is missing (run --write-docs)")

    try:
        hacs = json.loads(HACS_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        hacs = {}
        err("hacs.json unreadable: %s" % exc)
    for key in ("name", "filename"):
        if not hacs.get(key):
            err("hacs.json needs %s" % key)
    if hacs.get("filename") and not (ROOT / "themes" / hacs["filename"]).is_file():
        err("hacs.json filename not found under themes/: %s" % hacs["filename"])

    for path in tracked_files():
        if path.suffix.lower() in (".png", ".jpg", ".jpeg", ".gif", ".woff2", ".webp"):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for ch in DASHES:
            if ch in text:
                err("em or en dash (U+%04X) in %s" % (ord(ch), path.relative_to(ROOT)))
        if path.parent.name == "card-mod":
            known = set(EXPECTED) | HA_VARS
            for name in VAR_RE.findall(text):
                if name not in known:
                    err("unknown variable var(--%s) in %s" % (name, path.relative_to(ROOT)))
            if BAD_COLOUR_FUNCS.search(text):
                err("colour notation not allowed in %s (use #hex or rgb/rgba)" % path.relative_to(ROOT))
            for c in COLOUR_RE.findall(text):
                if norm(c) not in ALLOWED_COLOURS:
                    err("colour literal not allowed in %s: %s" % (path.relative_to(ROOT), c))

    for css in sorted((ROOT / "card-mod").glob("*.css")):
        snippet = css.with_suffix(".yaml")
        try:
            style = load_yaml(snippet.read_text(encoding="utf-8"))["card_mod"]["style"]
        except (OSError, KeyError, TypeError, ValueError, yaml.YAMLError):
            err("card-mod/%s needs a card_mod: style: block" % snippet.name)
            continue
        if style.strip() != css.read_text(encoding="utf-8").strip():
            err("card-mod/%s does not match %s" % (snippet.name, css.name))

    if "--screenshots" in args:
        for rel in SCREENSHOTS:
            if not (ROOT / rel).is_file():
                err("missing screenshot: %s" % rel)

    return finish(len(required), len(colours))


def finish(required, colours):
    if errors:
        print("FAILED with %d problem(s):" % len(errors))
        for e in errors:
            print("  - " + e)
        return 1
    print("OK: 1 theme, 2 modes, %d required variables per mode, %d colour literals (all allowed), "
          "hacs.json valid, no em or en dashes" % (required, colours))
    return 0


if __name__ == "__main__":
    sys.exit(main())
