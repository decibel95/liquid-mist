#!/usr/bin/env python3
"""Validate the Liquid Mist theme repository.

Usage:
  python3 scripts/validate.py                 check everything
  python3 scripts/validate.py --screenshots   also require the README screenshots
  python3 scripts/validate.py --write-docs    regenerate docs/variables.md and docs/colours.md, then check

What is checked:
  - every theme value as written (EXPECTED) and as resolved after following var() chains (RESOLVED);
  - every var(--x) in the theme points at a key defined in the same mode (no unknown names, no cycles);
  - in dark mode every colour resolves to its 1.0 value, except the media player;
  - the rgb-* triplets match the hex colours they belong to;
  - the colour literals, the colour notations and the dash rule;
  - WCAG contrast of the palette on the card glass (at least 3.0) and the exact contrast numbers;
  - every number d.dd in the README "Colours" section is a computed contrast value (the paragraph about
    version 1.0 is skipped);
  - docs/variables.md and docs/colours.md equal what this script would generate;
  - the card-mod snippets: known variables, allowed colours, .yaml equals .css, the power-flow-card-plus
    device mappings and the apexcharts-card color_list (exact, in order);
  - hacs.json and (with --screenshots) the README screenshots.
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
COLOURS_DOC = ROOT / "docs" / "colours.md"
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
PALETTE_VARS = [
    "liquid-mist-accent", "liquid-mist-neutral", "liquid-mist-warm", "liquid-mist-alert", "liquid-mist-blue",
    "liquid-mist-orange", "liquid-mist-purple", "liquid-mist-turquoise",
    "liquid-mist-device-1", "liquid-mist-device-2", "liquid-mist-device-3", "liquid-mist-device-4",
]
# The palette colours that are measured for contrast (the four device keys only point at them).
PALETTE_COLOURS = ["accent", "neutral", "warm", "alert", "blue", "orange", "purple", "turquoise"]
RGB_VARS = ["rgb-accent-color", "rgb-warning-color", "rgb-error-color", "rgb-success-color", "rgb-info-color"]
# rgb-<key> triplets and the colour key each one must equal (HA only derives them from hex values).
RGB_PAIRS = {"rgb-primary-color": "primary-color", "rgb-accent-color": "accent-color",
             "rgb-warning-color": "warning-color", "rgb-error-color": "error-color",
             "rgb-success-color": "success-color", "rgb-info-color": "info-color"}
OTHER_VARS = [
    "lovelace-background", "ha-card-background", "ha-card-backdrop-filter", "ha-card-border-color",
    "ha-card-border-width", "ha-card-border-radius", "ha-badge-border-radius", "ha-card-box-shadow",
    "card-background-color", "primary-background-color", "secondary-background-color",
    "rgb-card-background-color", "ha-font-family-body", "ha-font-family-heading", "primary-color",
    "accent-color", "rgb-primary-color", "text-primary-color", "primary-text-color",
    "rgb-primary-text-color", "secondary-text-color", "disabled-text-color", "divider-color",
    "error-color", "warning-color", "success-color", "info-color",
]
# Contrast of every palette colour on the glass, "glass / tile circle": (light, dark). WCAG 2, see docs/colours.md.
EXPECTED_CONTRAST = {
    "accent": (("16.85", "10.98"), ("15.87", "9.07")),
    "neutral": (("4.35", "3.42"), ("13.49", "8.14")),
    "warm": (("4.59", "3.51"), ("12.16", "7.68")),
    "alert": (("4.41", "3.25"), ("6.73", "5.01")),
    "blue": (("4.30", "3.33"), ("8.06", "5.65")),
    "orange": (("6.30", "4.65"), ("8.49", "5.95")),
    "purple": (("4.20", "3.30"), ("7.88", "5.54")),
    "turquoise": (("4.23", "3.27"), ("10.08", "6.70")),
}
# Text on the glass: (primary, secondary) per mode.
EXPECTED_TEXT_CONTRAST = (("16.85", "5.00"), ("17.21", "10.12"))
MIN_PALETTE_CONTRAST = 3.0
# Every colour literal (normalised: lower case, no spaces) the theme may contain.
ALLOWED_COLOURS = {
    '#0b0e14', '#10141b', '#121318', '#40d3c8', '#5ab0ff', '#64748b', '#a99cff', '#b45309', '#d5dce6',
    '#00837b', '#1977c2', '#7768c5', '#8f4600', '#dc2626', '#e7e9ee', '#e9edf5', '#f4f6fa', '#f87171', '#f9f9fb', '#facc15', '#ff9447', '#ffffff',
    'rgba(0,0,0,.1)', 'rgba(0,0,0,.6)', 'rgba(16,20,27,.5)', 'rgba(16,20,27,.62)', 'rgba(169,156,255,.06)',
    'rgba(169,156,255,0)', 'rgba(18,20,26,.78)', 'rgba(235,240,248,.78)', 'rgba(244,246,250,.5)',
    'rgba(248,113,113,.08)', 'rgba(248,113,113,0)', 'rgba(248,249,252,.72)', 'rgba(250,204,21,.06)',
    'rgba(250,204,21,.08)', 'rgba(250,204,21,0)', 'rgba(255,148,71,.06)', 'rgba(255,148,71,0)',
    'rgba(255,255,255,.09)', 'rgba(255,255,255,.12)', 'rgba(255,255,255,.22)', 'rgba(255,255,255,.7)',
    'rgba(64,211,200,.08)', 'rgba(64,211,200,.10)', 'rgba(64,211,200,0)', 'rgba(90,176,255,.10)',
    'rgba(90,176,255,.12)', 'rgba(90,176,255,0)',
}

# The exact value of every variable as written in the theme: key -> value (same in both modes) or (light, dark).
# Role keys (energy, state, base colours) are the same var(--liquid-mist-x) string in both modes.
EXPECTED = {'liquid-mist-accent': ('#10141b', '#e9edf5'),
 'liquid-mist-neutral': ('#64748b', '#d5dce6'),
 'liquid-mist-warm': ('#b45309', '#facc15'),
 'liquid-mist-alert': ('#dc2626', '#f87171'),
 'liquid-mist-blue': ('#1977c2', '#5ab0ff'),
 'liquid-mist-orange': ('#8f4600', '#ff9447'),
 'liquid-mist-purple': ('#7768c5', '#a99cff'),
 'liquid-mist-turquoise': ('#00837b', '#40d3c8'),
 'liquid-mist-device-1': 'var(--liquid-mist-orange)',
 'liquid-mist-device-2': 'var(--liquid-mist-purple)',
 'liquid-mist-device-3': 'var(--liquid-mist-turquoise)',
 'liquid-mist-device-4': 'var(--liquid-mist-blue)',
 'lovelace-background': ('radial-gradient(ellipse 70% 55% at 12% 8%,rgba(90,176,255,.10),rgba(90,176,255,0) '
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
 'primary-color': 'var(--liquid-mist-accent)',
 'accent-color': 'var(--liquid-mist-accent)',
 'rgb-primary-color': ('16, 20, 27', '233, 237, 245'),
 'text-primary-color': ('#ffffff', '#10141b'),
 'primary-text-color': ('#10141b', '#f4f6fa'),
 'rgb-primary-text-color': ('16, 20, 27', '244, 246, 250'),
 'secondary-text-color': ('rgba(16,20,27,.62)', 'rgba(235,240,248,.78)'),
 'disabled-text-color': ('rgba(16,20,27,.5)', 'rgba(244,246,250,.5)'),
 'divider-color': ('rgba(0,0,0,.1)', 'rgba(255,255,255,.09)'),
 'error-color': 'var(--liquid-mist-alert)',
 'warning-color': 'var(--liquid-mist-warm)',
 'success-color': 'var(--liquid-mist-neutral)',
 'info-color': 'var(--liquid-mist-neutral)',
 'energy-solar-color': 'var(--liquid-mist-warm)',
 'energy-grid-consumption-color': 'var(--liquid-mist-blue)',
 'energy-grid-return-color': 'var(--liquid-mist-purple)',
 'energy-battery-in-color': 'var(--liquid-mist-turquoise)',
 'energy-battery-out-color': 'var(--liquid-mist-turquoise)',
 'energy-non-fossil-color': 'var(--liquid-mist-neutral)',
 'energy-gas-color': 'var(--liquid-mist-orange)',
 'energy-heat-color': 'var(--liquid-mist-orange)',
 'energy-water-color': 'var(--liquid-mist-blue)',
 'state-active-color': 'var(--liquid-mist-neutral)',
 'state-alarm_control_panel-armed_away-color': 'var(--liquid-mist-neutral)',
 'state-alarm_control_panel-armed_custom_bypass-color': 'var(--liquid-mist-neutral)',
 'state-alarm_control_panel-armed_home-color': 'var(--liquid-mist-neutral)',
 'state-alarm_control_panel-armed_night-color': 'var(--liquid-mist-neutral)',
 'state-alarm_control_panel-armed_vacation-color': 'var(--liquid-mist-neutral)',
 'state-alarm_control_panel-arming-color': 'var(--liquid-mist-warm)',
 'state-alarm_control_panel-disarming-color': 'var(--liquid-mist-warm)',
 'state-alarm_control_panel-pending-color': 'var(--liquid-mist-warm)',
 'state-alarm_control_panel-triggered-color': 'var(--liquid-mist-alert)',
 'state-alert-off-color': 'var(--liquid-mist-warm)',
 'state-alert-on-color': 'var(--liquid-mist-alert)',
 'state-binary_sensor-active-color': 'var(--liquid-mist-neutral)',
 'state-binary_sensor-battery-on-color': 'var(--liquid-mist-alert)',
 'state-binary_sensor-carbon_monoxide-on-color': 'var(--liquid-mist-alert)',
 'state-binary_sensor-gas-on-color': 'var(--liquid-mist-alert)',
 'state-binary_sensor-glass_break-on-color': 'var(--liquid-mist-alert)',
 'state-binary_sensor-heat-on-color': 'var(--liquid-mist-alert)',
 'state-binary_sensor-lock-on-color': 'var(--liquid-mist-warm)',
 'state-binary_sensor-moisture-on-color': 'var(--liquid-mist-alert)',
 'state-binary_sensor-problem-on-color': 'var(--liquid-mist-alert)',
 'state-binary_sensor-safety-on-color': 'var(--liquid-mist-alert)',
 'state-binary_sensor-smoke-on-color': 'var(--liquid-mist-alert)',
 'state-binary_sensor-sound-on-color': 'var(--liquid-mist-alert)',
 'state-binary_sensor-tamper-on-color': 'var(--liquid-mist-alert)',
 'state-climate-auto-color': 'var(--liquid-mist-purple)',
 'state-climate-cool-color': 'var(--liquid-mist-blue)',
 'state-climate-dry-color': 'var(--liquid-mist-turquoise)',
 'state-climate-fan_only-color': 'var(--liquid-mist-neutral)',
 'state-climate-heat-color': 'var(--liquid-mist-orange)',
 'state-climate-heat-cool-color': 'var(--liquid-mist-purple)',
 'state-cover-active-color': 'var(--liquid-mist-neutral)',
 'state-device_tracker-active-color': 'var(--liquid-mist-neutral)',
 'state-device_tracker-home-color': 'var(--liquid-mist-neutral)',
 'state-fan-active-color': 'var(--liquid-mist-neutral)',
 'state-humidifier-on-color': 'var(--liquid-mist-neutral)',
 'state-icon-color': ('rgba(16,20,27,.62)', 'rgba(235,240,248,.78)'),
 'state-icon-error-color': 'var(--liquid-mist-alert)',
 'state-inactive-color': ('rgba(16,20,27,.62)', 'rgba(235,240,248,.78)'),
 'state-lawn_mower-active-color': 'var(--liquid-mist-neutral)',
 'state-lawn_mower-error-color': 'var(--liquid-mist-alert)',
 'state-light-active-color': 'var(--liquid-mist-warm)',
 'state-lock-jammed-color': 'var(--liquid-mist-alert)',
 'state-lock-locked-color': 'var(--liquid-mist-neutral)',
 'state-lock-locking-color': 'var(--liquid-mist-neutral)',
 'state-lock-open-color': 'var(--liquid-mist-warm)',
 'state-lock-opening-color': 'var(--liquid-mist-neutral)',
 'state-lock-unlocked-color': 'var(--liquid-mist-warm)',
 'state-lock-unlocking-color': 'var(--liquid-mist-neutral)',
 'state-media_player-active-color': 'var(--liquid-mist-purple)',
 'state-person-active-color': 'var(--liquid-mist-neutral)',
 'state-person-home-color': 'var(--liquid-mist-neutral)',
 'state-plant-active-color': 'var(--liquid-mist-alert)',
 'state-sensor-battery-high-color': 'var(--liquid-mist-neutral)',
 'state-sensor-battery-low-color': 'var(--liquid-mist-alert)',
 'state-sensor-battery-medium-color': 'var(--liquid-mist-warm)',
 'state-siren-active-color': 'var(--liquid-mist-alert)',
 'state-sun-above_horizon-color': 'var(--liquid-mist-neutral)',
 'state-sun-below_horizon-color': 'var(--liquid-mist-neutral)',
 'state-switch-active-color': 'var(--liquid-mist-neutral)',
 'state-unavailable-color': ('rgba(16,20,27,.5)', 'rgba(244,246,250,.5)'),
 'state-update-active-color': 'var(--liquid-mist-neutral)',
 'state-vacuum-active-color': 'var(--liquid-mist-neutral)',
 'state-vacuum-error-color': 'var(--liquid-mist-alert)',
 'state-valve-active-color': 'var(--liquid-mist-neutral)',
 'state-water_heater-eco-color': 'var(--liquid-mist-neutral)',
 'state-water_heater-electric-color': 'var(--liquid-mist-neutral)',
 'state-water_heater-gas-color': 'var(--liquid-mist-neutral)',
 'state-water_heater-heat_pump-color': 'var(--liquid-mist-neutral)',
 'state-water_heater-high_demand-color': 'var(--liquid-mist-neutral)',
 'state-water_heater-performance-color': 'var(--liquid-mist-neutral)',
 'state-weather-clear_night-color': 'var(--liquid-mist-neutral)',
 'state-weather-cloudy-color': 'var(--liquid-mist-neutral)',
 'state-weather-exceptional-color': 'var(--liquid-mist-alert)',
 'state-weather-fog-color': 'var(--liquid-mist-neutral)',
 'state-weather-hail-color': 'var(--liquid-mist-neutral)',
 'state-weather-lightning-color': 'var(--liquid-mist-neutral)',
 'state-weather-lightning_rainy-color': 'var(--liquid-mist-neutral)',
 'state-weather-partlycloudy-color': 'var(--liquid-mist-neutral)',
 'state-weather-pouring-color': 'var(--liquid-mist-neutral)',
 'state-weather-rainy-color': 'var(--liquid-mist-neutral)',
 'state-weather-snowy-color': 'var(--liquid-mist-neutral)',
 'state-weather-snowy_rainy-color': 'var(--liquid-mist-neutral)',
 'state-weather-sunny-color': 'var(--liquid-mist-neutral)',
 'state-weather-windy-color': 'var(--liquid-mist-neutral)',
 'state-weather-windy_variant-color': 'var(--liquid-mist-neutral)',
 'state-climate-heat_cool-color': 'var(--liquid-mist-purple)',
 'ha-switch-checked-background-color': 'var(--primary-color)',
 'ha-switch-checked-border-color': 'var(--primary-color)',
 'ha-switch-checked-thumb-background-color': 'var(--text-primary-color)',
 'ha-switch-checked-thumb-border-color': 'var(--text-primary-color)',
 'rgb-accent-color': ('16, 20, 27', '233, 237, 245'),
 'rgb-warning-color': ('180, 83, 9', '250, 204, 21'),
 'rgb-error-color': ('220, 38, 38', '248, 113, 113'),
 'rgb-success-color': ('100, 116, 139', '213, 220, 230'),
 'rgb-info-color': ('100, 116, 139', '213, 220, 230')}

# The fully resolved colour (light, dark) of every colour key, after following var() chains. A typo in a var name or
# in a role mapping fails here even when the written value looks plausible.
RESOLVED = {'liquid-mist-accent': ('#10141b', '#e9edf5'),
 'liquid-mist-neutral': ('#64748b', '#d5dce6'),
 'liquid-mist-warm': ('#b45309', '#facc15'),
 'liquid-mist-alert': ('#dc2626', '#f87171'),
 'liquid-mist-blue': ('#1977c2', '#5ab0ff'),
 'liquid-mist-orange': ('#8f4600', '#ff9447'),
 'liquid-mist-purple': ('#7768c5', '#a99cff'),
 'liquid-mist-turquoise': ('#00837b', '#40d3c8'),
 'liquid-mist-device-1': ('#8f4600', '#ff9447'),
 'liquid-mist-device-2': ('#7768c5', '#a99cff'),
 'liquid-mist-device-3': ('#00837b', '#40d3c8'),
 'liquid-mist-device-4': ('#1977c2', '#5ab0ff'),
 'primary-color': ('#10141b', '#e9edf5'),
 'accent-color': ('#10141b', '#e9edf5'),
 'error-color': ('#dc2626', '#f87171'),
 'warning-color': ('#b45309', '#facc15'),
 'success-color': ('#64748b', '#d5dce6'),
 'info-color': ('#64748b', '#d5dce6'),
 'energy-solar-color': ('#b45309', '#facc15'),
 'energy-grid-consumption-color': ('#1977c2', '#5ab0ff'),
 'energy-grid-return-color': ('#7768c5', '#a99cff'),
 'energy-battery-in-color': ('#00837b', '#40d3c8'),
 'energy-battery-out-color': ('#00837b', '#40d3c8'),
 'energy-non-fossil-color': ('#64748b', '#d5dce6'),
 'energy-gas-color': ('#8f4600', '#ff9447'),
 'energy-heat-color': ('#8f4600', '#ff9447'),
 'energy-water-color': ('#1977c2', '#5ab0ff'),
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
 'state-climate-auto-color': ('#7768c5', '#a99cff'),
 'state-climate-cool-color': ('#1977c2', '#5ab0ff'),
 'state-climate-dry-color': ('#00837b', '#40d3c8'),
 'state-climate-fan_only-color': ('#64748b', '#d5dce6'),
 'state-climate-heat-color': ('#8f4600', '#ff9447'),
 'state-climate-heat-cool-color': ('#7768c5', '#a99cff'),
 'state-cover-active-color': ('#64748b', '#d5dce6'),
 'state-device_tracker-active-color': ('#64748b', '#d5dce6'),
 'state-device_tracker-home-color': ('#64748b', '#d5dce6'),
 'state-fan-active-color': ('#64748b', '#d5dce6'),
 'state-humidifier-on-color': ('#64748b', '#d5dce6'),
 'state-icon-error-color': ('#dc2626', '#f87171'),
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
 'state-media_player-active-color': ('#7768c5', '#a99cff'),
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
 'state-climate-heat_cool-color': ('#7768c5', '#a99cff'),
 'ha-switch-checked-background-color': ('#10141b', '#e9edf5'),
 'ha-switch-checked-border-color': ('#10141b', '#e9edf5'),
 'ha-switch-checked-thumb-background-color': ('#ffffff', '#10141b'),
 'ha-switch-checked-thumb-border-color': ('#ffffff', '#10141b')}

# The Liquid Mist 1.0 dark values. In 1.1 every dark value must resolve to its 1.0 value, except the media player.
DARK_1_0 = {'primary-color': '#e9edf5',
 'accent-color': '#e9edf5',
 'error-color': '#f87171',
 'warning-color': '#facc15',
 'success-color': '#d5dce6',
 'info-color': '#d5dce6',
 'energy-solar-color': '#facc15',
 'energy-grid-consumption-color': '#5ab0ff',
 'energy-grid-return-color': '#a99cff',
 'energy-battery-in-color': '#40d3c8',
 'energy-battery-out-color': '#40d3c8',
 'energy-non-fossil-color': '#d5dce6',
 'energy-gas-color': '#ff9447',
 'energy-heat-color': '#ff9447',
 'energy-water-color': '#5ab0ff',
 'state-active-color': '#d5dce6',
 'state-alarm_control_panel-armed_away-color': '#d5dce6',
 'state-alarm_control_panel-armed_custom_bypass-color': '#d5dce6',
 'state-alarm_control_panel-armed_home-color': '#d5dce6',
 'state-alarm_control_panel-armed_night-color': '#d5dce6',
 'state-alarm_control_panel-armed_vacation-color': '#d5dce6',
 'state-alarm_control_panel-arming-color': '#facc15',
 'state-alarm_control_panel-disarming-color': '#facc15',
 'state-alarm_control_panel-pending-color': '#facc15',
 'state-alarm_control_panel-triggered-color': '#f87171',
 'state-alert-off-color': '#facc15',
 'state-alert-on-color': '#f87171',
 'state-binary_sensor-active-color': '#d5dce6',
 'state-binary_sensor-battery-on-color': '#f87171',
 'state-binary_sensor-carbon_monoxide-on-color': '#f87171',
 'state-binary_sensor-gas-on-color': '#f87171',
 'state-binary_sensor-glass_break-on-color': '#f87171',
 'state-binary_sensor-heat-on-color': '#f87171',
 'state-binary_sensor-lock-on-color': '#facc15',
 'state-binary_sensor-moisture-on-color': '#f87171',
 'state-binary_sensor-problem-on-color': '#f87171',
 'state-binary_sensor-safety-on-color': '#f87171',
 'state-binary_sensor-smoke-on-color': '#f87171',
 'state-binary_sensor-sound-on-color': '#f87171',
 'state-binary_sensor-tamper-on-color': '#f87171',
 'state-climate-auto-color': '#a99cff',
 'state-climate-cool-color': '#5ab0ff',
 'state-climate-dry-color': '#40d3c8',
 'state-climate-fan_only-color': '#d5dce6',
 'state-climate-heat-color': '#ff9447',
 'state-climate-heat-cool-color': '#a99cff',
 'state-cover-active-color': '#d5dce6',
 'state-device_tracker-active-color': '#d5dce6',
 'state-device_tracker-home-color': '#d5dce6',
 'state-fan-active-color': '#d5dce6',
 'state-humidifier-on-color': '#d5dce6',
 'state-icon-error-color': '#f87171',
 'state-lawn_mower-active-color': '#d5dce6',
 'state-lawn_mower-error-color': '#f87171',
 'state-light-active-color': '#facc15',
 'state-lock-jammed-color': '#f87171',
 'state-lock-locked-color': '#d5dce6',
 'state-lock-locking-color': '#d5dce6',
 'state-lock-open-color': '#facc15',
 'state-lock-opening-color': '#d5dce6',
 'state-lock-unlocked-color': '#facc15',
 'state-lock-unlocking-color': '#d5dce6',
 'state-media_player-active-color': '#d5dce6',
 'state-person-active-color': '#d5dce6',
 'state-person-home-color': '#d5dce6',
 'state-plant-active-color': '#f87171',
 'state-sensor-battery-high-color': '#d5dce6',
 'state-sensor-battery-low-color': '#f87171',
 'state-sensor-battery-medium-color': '#facc15',
 'state-siren-active-color': '#f87171',
 'state-sun-above_horizon-color': '#d5dce6',
 'state-sun-below_horizon-color': '#d5dce6',
 'state-switch-active-color': '#d5dce6',
 'state-update-active-color': '#d5dce6',
 'state-vacuum-active-color': '#d5dce6',
 'state-vacuum-error-color': '#f87171',
 'state-valve-active-color': '#d5dce6',
 'state-water_heater-eco-color': '#d5dce6',
 'state-water_heater-electric-color': '#d5dce6',
 'state-water_heater-gas-color': '#d5dce6',
 'state-water_heater-heat_pump-color': '#d5dce6',
 'state-water_heater-high_demand-color': '#d5dce6',
 'state-water_heater-performance-color': '#d5dce6',
 'state-weather-clear_night-color': '#d5dce6',
 'state-weather-cloudy-color': '#d5dce6',
 'state-weather-exceptional-color': '#f87171',
 'state-weather-fog-color': '#d5dce6',
 'state-weather-hail-color': '#d5dce6',
 'state-weather-lightning-color': '#d5dce6',
 'state-weather-lightning_rainy-color': '#d5dce6',
 'state-weather-partlycloudy-color': '#d5dce6',
 'state-weather-pouring-color': '#d5dce6',
 'state-weather-rainy-color': '#d5dce6',
 'state-weather-snowy-color': '#d5dce6',
 'state-weather-snowy_rainy-color': '#d5dce6',
 'state-weather-sunny-color': '#d5dce6',
 'state-weather-windy-color': '#d5dce6',
 'state-weather-windy_variant-color': '#d5dce6',
 'state-climate-heat_cool-color': '#a99cff'}
DARK_CHANGED_IN_1_1 = {"state-media_player-active-color"}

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


POWER_FLOW_MAP = {
    "--individual-left-bottom-color": "device-1", "--individual-left-top-color": "device-2",
    "--individual-right-top-color": "device-3", "--individual-right-bottom-color": "device-4",
    "--icon-individual-left-bottom-color": "device-1", "--icon-individual-left-top-color": "device-2",
    "--icon-individual-right-top-color": "device-3", "--icon-individual-right-bottom-color": "device-4",
    "--icon-individual-bottom-color": "device-1", "--icon-individual-top-color": "device-2",
}
APEX_COLOR_LIST = ["accent", "blue", "orange", "turquoise", "purple", "warm", "neutral", "alert"]

VAR_USE_RE = re.compile(r"var\(\s*--([A-Za-z0-9_-]+)\s*\)")


def resolve(eff, key, trail=()):
    """Follow var(--x) references of eff[key] until a literal is left. Raises ValueError on a bad reference."""
    if key in trail:
        raise ValueError("circular reference: %s" % " -> ".join(trail + (key,)))
    if key not in eff:
        raise ValueError("%s is not defined in this mode" % key)
    value = eff[key]
    if not isinstance(value, str):
        return value

    def sub(match):
        name = match.group(1)
        if name not in eff:
            if name in HA_VARS:
                return match.group(0)
            raise ValueError("var(--%s) in %s names a key that is not defined in this mode" % (name, key))
        return resolve(eff, name, trail + (key,))

    return VAR_USE_RE.sub(sub, value)


def resolved_or_none(eff, key):
    try:
        return resolve(eff, key)
    except ValueError:
        return None


def hex_to_rgb(value):
    value = value.strip().lstrip("#")
    if len(value) == 3:
        value = "".join(c * 2 for c in value)
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def parse_rgba(value):
    """'rgba(r,g,b,a)' or '#rrggbb' -> (r, g, b, a)."""
    value = value.strip()
    if value.startswith("#"):
        return hex_to_rgb(value) + (1.0,)
    nums = [float(x) for x in re.findall(r"[\d.]+", value)]
    return (nums[0], nums[1], nums[2], nums[3] if len(nums) > 3 else 1.0)


def blend(top, bottom, alpha):
    """Composite colour `top` at opacity `alpha` over `bottom`, unrounded."""
    return tuple(t * alpha + b * (1 - alpha) for t, b in zip(top, bottom))


def luminance(rgb):
    def lin(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def contrast_data(body, modes):
    """Contrast numbers per mode, by the method of docs/colours.md. Returns None if a value cannot be read."""
    data = {}
    try:
        for mode in MODES:
            eff = effective(body, modes, mode)
            page = hex_to_rgb(resolve(eff, "primary-background-color"))
            card = parse_rgba(resolve(eff, "ha-card-background"))
            glass = blend(card[:3], page, card[3])
            colours = {}
            for name in PALETTE_COLOURS:
                rgb = hex_to_rgb(resolve(eff, "liquid-mist-" + name))
                circle = blend(rgb, glass, 0.2)
                colours[name] = (ratio(rgb, glass), ratio(rgb, circle))
            primary = parse_rgba(resolve(eff, "primary-text-color"))
            secondary = parse_rgba(resolve(eff, "secondary-text-color"))
            text = (ratio(blend(primary[:3], glass, primary[3]), glass),
                    ratio(blend(secondary[:3], glass, secondary[3]), glass))
            data[mode] = {"glass": glass, "colours": colours, "text": text}
    except (ValueError, IndexError, KeyError):
        return None
    return data


def table_rows(body, modes):
    keys = [k for k in body if k != "modes"]
    for mode in MODES:
        keys += [k for k in modes[mode] if k not in keys]
    light, dark = effective(body, modes, "light"), effective(body, modes, "dark")
    return [(k, light.get(k, ""), dark.get(k, ""), resolved_or_none(light, k), resolved_or_none(dark, k))
            for k in keys]


def variables_text(body, modes):
    lines = [
        "# Variables",
        "",
        "Every variable Liquid Mist sets, with its light and dark value. "
        "A value that points at another variable is shown as written, then as the colour it resolves to "
        "(`var(--liquid-mist-blue)` \u2192 `#1977c2`). "
        "This file is generated: run `python3 scripts/validate.py --write-docs`.",
        "",
        "| Variable | Light | Dark |",
        "| --- | --- | --- |",
    ]

    def cell(value, resolved):
        text = "`%s`" % str(value).replace("|", "\\|")
        if isinstance(value, str) and "var(" in value and resolved and resolved != value:
            text += " \u2192 `%s`" % resolved.replace("|", "\\|")
        return text

    for k, lv, dv, lr, dr in table_rows(body, modes):
        lines.append("| `--%s` | %s | %s |" % (k, cell(lv, lr), cell(dv, dr)))
    lines.append("")
    return "\n".join(lines)


ROLES = {
    "accent": "Ink, the primary colour",
    "neutral": "Slate: active and ok states",
    "warm": "Amber: lights on, solar, warnings",
    "alert": "Errors and alerts",
    "blue": "Grid, cooling, water",
    "orange": "Gas, heat, heating",
    "purple": "Grid return, auto, media playing",
    "turquoise": "Battery, dry",
}


def colours_text(body, modes, data):
    light_eff, dark_eff = (effective(body, modes, m) for m in MODES)
    lines = [
        "# Colours",
        "",
        "The twelve palette variables of Liquid Mist and how readable each colour is on the card glass. "
        "This file is generated: run `python3 scripts/validate.py --write-docs`.",
        "",
        "## Palette",
        "",
        "| Variable | Role | Light | On glass | Icon on circle | Dark | On glass | Icon on circle |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for name in PALETTE_COLOURS:
        row = ["`--liquid-mist-%s`" % name, ROLES[name]]
        for mode, eff in zip(MODES, (light_eff, dark_eff)):
            on_glass, on_circle = data[mode]["colours"][name]
            row += ["`%s`" % eff["liquid-mist-" + name], "%.2f" % on_glass, "%.2f" % on_circle]
        lines.append("| " + " | ".join(row) + " |")
    lines += [
        "",
        "The four device variables (`--liquid-mist-device-1` to `--liquid-mist-device-4`) are for "
        "power-flow-card-plus. By default they point at orange, purple, turquoise and blue.",
        "",
        "## Text",
        "",
        "Text on the card glass, in the same way:",
        "",
    ]
    for mode in MODES:
        primary, secondary = data[mode]["text"]
        lines.append("- %s mode: primary text %.2f, secondary text %.2f" % (mode.capitalize(), primary, secondary))
    lines += [
        "",
        "## Method",
        "",
        "Contrast is the WCAG 2 ratio of relative luminance, with the sRGB threshold 0.03928. "
        "The glass is the card background laid over the plain page colour, without rounding: "
        "in light mode `rgba(248,249,252,.72)` over `#e7e9ee`, in dark mode `rgba(18,20,26,.78)` over `#0b0e14`. "
        "The first number for a colour is the colour on the glass. "
        "The tile circle is the colour at 20 % over the glass, which is how Home Assistant draws the background "
        "of a tile icon, and the second number is the icon in the colour on that circle. "
        "Numbers have two decimals.",
        "",
        "Every palette colour is at least 3.0 on the glass, the limit for graphics and icons (WCAG 1.4.11). "
        "The light hues are made for graphics: lines, rings, icons and fills. Do not use them for small text.",
        "",
    ]
    return "\n".join(lines)


def check_docs(body, modes, write):
    """Compare (or with write=True, write) the generated docs, full text."""
    data = contrast_data(body, modes)
    docs = [(VARIABLES_DOC, variables_text(body, modes))]
    if data is not None:
        docs.append((COLOURS_DOC, colours_text(body, modes, data)))
    for path, text in docs:
        rel = path.relative_to(ROOT)
        if write:
            path.write_text(text, encoding="utf-8")
        elif not path.exists():
            err("%s is missing (run --write-docs)" % rel)
        elif path.read_text(encoding="utf-8") != text:
            err("%s is out of date (run --write-docs)" % rel)


def check_resolved(body, modes):
    """var() references, resolved colours, the dark mode 1.0 guarantee and the rgb-* triplets."""
    for mode in MODES:
        eff = effective(body, modes, mode)
        idx = MODES.index(mode)
        for key, value in eff.items():
            if not isinstance(value, str):
                continue
            for name in VAR_RE.findall(value):
                if name not in eff and name not in HA_VARS:
                    err("var(--%s) in %s (%s mode) names a key that is not defined in that mode" % (name, key, mode))
            try:
                resolve(eff, key)
            except ValueError as exc:
                if "not defined" not in str(exc):
                    err("%s mode: %s" % (mode, exc))
        bad_palette = {k for k in PALETTE_VARS if k in eff and k in EXPECTED and eff[k] != (EXPECTED[k] if isinstance(EXPECTED[k], str) else EXPECTED[k][idx])}
        for key, want in RESOLVED.items():
            root = key
            for _ in range(len(eff)):
                m = re.fullmatch(r"var\(--([A-Za-z0-9_-]+)\)", str(eff.get(root, "")).strip())
                if not m:
                    break
                root = m.group(1)
            if root in bad_palette:
                continue
            got = resolved_or_none(eff, key)
            if got is not None and got != want[idx]:
                err("resolved value in %s mode: %s is %r, expected %r" % (mode, key, got, want[idx]))
        if mode == "dark":
            for key, old in DARK_1_0.items():
                if key in DARK_CHANGED_IN_1_1:
                    continue
                got = resolved_or_none(eff, key)
                if got is not None and got != old:
                    err("dark mode must keep its 1.0 value: %s resolves to %r, 1.0 had %r" % (key, got, old))
        for rgb_key, colour_key in RGB_PAIRS.items():
            colour = resolved_or_none(eff, colour_key)
            if colour and colour.startswith("#") and rgb_key in eff:
                want = ", ".join(str(c) for c in hex_to_rgb(colour))
                if eff[rgb_key] != want:
                    err("%s mode: %s is %r but %s is %s (%r)" % (mode, rgb_key, eff[rgb_key], colour_key, colour, want))


def check_snippets():
    """The power-flow-card-plus device mappings and the apexcharts-card color_list, exactly."""
    try:
        css = (ROOT / "card-mod" / "power-flow-card-plus.css").read_text(encoding="utf-8")
        for key, device in POWER_FLOW_MAP.items():
            m = re.search(re.escape(key) + r"\s*:\s*([^;]+);", css)
            want = "var(--liquid-mist-%s)" % device
            if not m or m.group(1).strip() != want:
                err("card-mod/power-flow-card-plus.css: %s must be %s" % (key, want))
    except OSError as exc:
        err("card-mod/power-flow-card-plus.css unreadable: %s" % exc)
    try:
        data = load_yaml((ROOT / "card-mod" / "apexcharts-card.yaml").read_text(encoding="utf-8"))
        got = data.get("color_list") if isinstance(data, dict) else None
    except (OSError, ValueError, yaml.YAMLError) as exc:
        got = None
        err("card-mod/apexcharts-card.yaml unreadable: %s" % exc)
    want = ["var(--liquid-mist-%s)" % n for n in APEX_COLOR_LIST]
    if got != want:
        err("card-mod/apexcharts-card.yaml: color_list is %r, expected %r" % (got, want))


def check_readme_numbers(body, modes):
    """Every number d.dd in the README Colours section must be a computed contrast value."""
    data = contrast_data(body, modes)
    if data is None:
        return
    allowed = set()
    for mode in MODES:
        for pair in data[mode]["colours"].values():
            allowed.update("%.2f" % v for v in pair)
        allowed.update("%.2f" % v for v in data[mode]["text"])
    try:
        text = (ROOT / "README.md").read_text(encoding="utf-8")
    except OSError as exc:
        err("README.md unreadable: %s" % exc)
        return
    m = re.search(r"^## Colours\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        err("README.md has no Colours section")
        return
    for para in m.group(1).split("\n\n"):
        if "version 1.0" in para:
            continue
        for num in re.findall(r"(?<![\d.])\d+\.\d\d(?![\d.])", para):
            if num not in allowed:
                err("README Colours section: %s is not a computed contrast value" % num)


def check_contrast(body, modes):
    data = contrast_data(body, modes)
    if data is None:
        err("contrast could not be computed (a palette, background or text colour is missing or unreadable)")
        return
    for mi, mode in enumerate(MODES):
        for name in PALETTE_COLOURS:
            on_glass, on_circle = data[mode]["colours"][name]
            if on_glass < MIN_PALETTE_CONTRAST:
                err("%s mode: liquid-mist-%s is %.2f on the glass, the minimum is %.1f"
                    % (mode, name, on_glass, MIN_PALETTE_CONTRAST))
            got = ("%.2f" % on_glass, "%.2f" % on_circle)
            want = EXPECTED_CONTRAST[name][mi]
            if got != want:
                err("%s mode: contrast of liquid-mist-%s is %s (glass, circle), expected %s" % (mode, name, got, want))
        got = tuple("%.2f" % v for v in data[mode]["text"])
        if got != EXPECTED_TEXT_CONTRAST[mi]:
            err("%s mode: text contrast is %s (primary, secondary), expected %s"
                % (mode, got, EXPECTED_TEXT_CONTRAST[mi]))


def main():
    args = set(sys.argv[1:])
    body, modes = load_theme()
    if body is None:
        return finish(0, 0)
    required = STATE_VARS + ALIAS_VARS + ENERGY_VARS + OTHER_VARS + SWITCH_VARS + PALETTE_VARS + RGB_VARS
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

    check_resolved(body, modes)
    check_contrast(body, modes)
    check_readme_numbers(body, modes)
    check_snippets()
    check_docs(body, modes, write="--write-docs" in args)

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
