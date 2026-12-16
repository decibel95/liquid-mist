# Variables

Every variable Liquid Mist sets, with its light and dark value. A value that points at another variable is shown as written, then as the colour it resolves to (`var(--liquid-mist-blue)` → `#1977c2`). This file is generated: run `python3 scripts/validate.py --write-docs`.

| Variable | Light | Dark |
| --- | --- | --- |
| `--ha-card-backdrop-filter` | `blur(30px) saturate(170%)` | `blur(30px) saturate(170%)` |
| `--ha-card-border-width` | `1px` | `1px` |
| `--ha-card-border-radius` | `26px` | `26px` |
| `--ha-badge-border-radius` | `18px` | `18px` |
| `--ha-font-family-body` | `'Liquid Inter', 'Inter', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` | `'Liquid Inter', 'Inter', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` |
| `--ha-font-family-heading` | `'Liquid Inter', 'Inter', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` | `'Liquid Inter', 'Inter', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` |
| `--energy-grid-consumption-color` | `var(--liquid-mist-blue)` → `#1977c2` | `var(--liquid-mist-blue)` → `#5ab0ff` |
| `--energy-grid-return-color` | `var(--liquid-mist-purple)` → `#7768c5` | `var(--liquid-mist-purple)` → `#a99cff` |
| `--energy-solar-color` | `var(--liquid-mist-warm)` → `#b45309` | `var(--liquid-mist-warm)` → `#facc15` |
| `--energy-battery-in-color` | `var(--liquid-mist-turquoise)` → `#00837b` | `var(--liquid-mist-turquoise)` → `#40d3c8` |
| `--energy-battery-out-color` | `var(--liquid-mist-turquoise)` → `#00837b` | `var(--liquid-mist-turquoise)` → `#40d3c8` |
| `--energy-gas-color` | `var(--liquid-mist-orange)` → `#8f4600` | `var(--liquid-mist-orange)` → `#ff9447` |
| `--energy-heat-color` | `var(--liquid-mist-orange)` → `#8f4600` | `var(--liquid-mist-orange)` → `#ff9447` |
| `--energy-water-color` | `var(--liquid-mist-blue)` → `#1977c2` | `var(--liquid-mist-blue)` → `#5ab0ff` |
| `--energy-non-fossil-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--primary-color` | `var(--liquid-mist-accent)` → `#10141b` | `var(--liquid-mist-accent)` → `#e9edf5` |
| `--accent-color` | `var(--liquid-mist-accent)` → `#10141b` | `var(--liquid-mist-accent)` → `#e9edf5` |
| `--error-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--warning-color` | `var(--liquid-mist-warm)` → `#b45309` | `var(--liquid-mist-warm)` → `#facc15` |
| `--success-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--info-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-active-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-alarm_control_panel-armed_away-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-alarm_control_panel-armed_custom_bypass-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-alarm_control_panel-armed_home-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-alarm_control_panel-armed_night-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-alarm_control_panel-armed_vacation-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-alarm_control_panel-arming-color` | `var(--liquid-mist-warm)` → `#b45309` | `var(--liquid-mist-warm)` → `#facc15` |
| `--state-alarm_control_panel-disarming-color` | `var(--liquid-mist-warm)` → `#b45309` | `var(--liquid-mist-warm)` → `#facc15` |
| `--state-alarm_control_panel-pending-color` | `var(--liquid-mist-warm)` → `#b45309` | `var(--liquid-mist-warm)` → `#facc15` |
| `--state-alarm_control_panel-triggered-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-alert-off-color` | `var(--liquid-mist-warm)` → `#b45309` | `var(--liquid-mist-warm)` → `#facc15` |
| `--state-alert-on-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-binary_sensor-active-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-binary_sensor-battery-on-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-binary_sensor-carbon_monoxide-on-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-binary_sensor-gas-on-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-binary_sensor-glass_break-on-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-binary_sensor-heat-on-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-binary_sensor-lock-on-color` | `var(--liquid-mist-warm)` → `#b45309` | `var(--liquid-mist-warm)` → `#facc15` |
| `--state-binary_sensor-moisture-on-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-binary_sensor-problem-on-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-binary_sensor-safety-on-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-binary_sensor-smoke-on-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-binary_sensor-sound-on-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-binary_sensor-tamper-on-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-climate-auto-color` | `var(--liquid-mist-purple)` → `#7768c5` | `var(--liquid-mist-purple)` → `#a99cff` |
| `--state-climate-cool-color` | `var(--liquid-mist-blue)` → `#1977c2` | `var(--liquid-mist-blue)` → `#5ab0ff` |
| `--state-climate-dry-color` | `var(--liquid-mist-turquoise)` → `#00837b` | `var(--liquid-mist-turquoise)` → `#40d3c8` |
| `--state-climate-fan_only-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-climate-heat-color` | `var(--liquid-mist-orange)` → `#8f4600` | `var(--liquid-mist-orange)` → `#ff9447` |
| `--state-climate-heat-cool-color` | `var(--liquid-mist-purple)` → `#7768c5` | `var(--liquid-mist-purple)` → `#a99cff` |
| `--state-climate-heat_cool-color` | `var(--liquid-mist-purple)` → `#7768c5` | `var(--liquid-mist-purple)` → `#a99cff` |
| `--state-cover-active-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-device_tracker-active-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-device_tracker-home-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-fan-active-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-humidifier-on-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-icon-error-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-lawn_mower-active-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-lawn_mower-error-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-light-active-color` | `var(--liquid-mist-warm)` → `#b45309` | `var(--liquid-mist-warm)` → `#facc15` |
| `--state-lock-jammed-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-lock-locked-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-lock-locking-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-lock-open-color` | `var(--liquid-mist-warm)` → `#b45309` | `var(--liquid-mist-warm)` → `#facc15` |
| `--state-lock-opening-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-lock-unlocked-color` | `var(--liquid-mist-warm)` → `#b45309` | `var(--liquid-mist-warm)` → `#facc15` |
| `--state-lock-unlocking-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-media_player-active-color` | `var(--liquid-mist-purple)` → `#7768c5` | `var(--liquid-mist-purple)` → `#a99cff` |
| `--state-person-active-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-person-home-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-plant-active-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-sensor-battery-high-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-sensor-battery-low-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-sensor-battery-medium-color` | `var(--liquid-mist-warm)` → `#b45309` | `var(--liquid-mist-warm)` → `#facc15` |
| `--state-siren-active-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-sun-above_horizon-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-sun-below_horizon-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-switch-active-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-update-active-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-vacuum-active-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-vacuum-error-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-valve-active-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-water_heater-eco-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-water_heater-electric-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-water_heater-gas-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-water_heater-heat_pump-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-water_heater-high_demand-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-water_heater-performance-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-weather-clear_night-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-weather-cloudy-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-weather-exceptional-color` | `var(--liquid-mist-alert)` → `#dc2626` | `var(--liquid-mist-alert)` → `#f87171` |
| `--state-weather-fog-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-weather-hail-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-weather-lightning-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-weather-lightning_rainy-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-weather-partlycloudy-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-weather-pouring-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-weather-rainy-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-weather-snowy-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-weather-snowy_rainy-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-weather-sunny-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-weather-windy-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--state-weather-windy_variant-color` | `var(--liquid-mist-neutral)` → `#64748b` | `var(--liquid-mist-neutral)` → `#d5dce6` |
| `--liquid-mist-accent` | `#10141b` | `#e9edf5` |
| `--liquid-mist-neutral` | `#64748b` | `#d5dce6` |
| `--liquid-mist-warm` | `#b45309` | `#facc15` |
| `--liquid-mist-alert` | `#dc2626` | `#f87171` |
| `--liquid-mist-blue` | `#1977c2` | `#5ab0ff` |
| `--liquid-mist-orange` | `#8f4600` | `#ff9447` |
| `--liquid-mist-purple` | `#7768c5` | `#a99cff` |
| `--liquid-mist-turquoise` | `#00837b` | `#40d3c8` |
| `--liquid-mist-device-1` | `var(--liquid-mist-orange)` → `#8f4600` | `var(--liquid-mist-orange)` → `#ff9447` |
| `--liquid-mist-device-2` | `var(--liquid-mist-purple)` → `#7768c5` | `var(--liquid-mist-purple)` → `#a99cff` |
| `--liquid-mist-device-3` | `var(--liquid-mist-turquoise)` → `#00837b` | `var(--liquid-mist-turquoise)` → `#40d3c8` |
| `--liquid-mist-device-4` | `var(--liquid-mist-blue)` → `#1977c2` | `var(--liquid-mist-blue)` → `#5ab0ff` |
| `--lovelace-background` | `radial-gradient(ellipse 70% 55% at 12% 8%,rgba(90,176,255,.10),rgba(90,176,255,0) 70%),radial-gradient(ellipse 60% 50% at 88% 34%,rgba(255,148,71,.06),rgba(255,148,71,0) 70%),radial-gradient(ellipse 60% 50% at 88% 34%,rgba(250,204,21,.08),rgba(250,204,21,0) 70%),radial-gradient(ellipse 70% 50% at 30% 96%,rgba(64,211,200,.08),rgba(64,211,200,0) 70%),radial-gradient(ellipse 70% 50% at 30% 96%,rgba(250,204,21,.06),rgba(250,204,21,0) 70%),#e7e9ee` | `radial-gradient(ellipse 70% 55% at 12% 8%,rgba(90,176,255,.12),rgba(90,176,255,0) 70%),radial-gradient(ellipse 60% 50% at 88% 34%,rgba(248,113,113,.08),rgba(248,113,113,0) 70%),radial-gradient(ellipse 60% 50% at 88% 34%,rgba(169,156,255,.06),rgba(169,156,255,0) 70%),radial-gradient(ellipse 70% 50% at 30% 96%,rgba(64,211,200,.10),rgba(64,211,200,0) 70%),#0b0e14` |
| `--ha-card-background` | `rgba(248,249,252,.72)` | `rgba(18,20,26,.78)` |
| `--ha-card-border-color` | `rgba(0,0,0,.1)` | `rgba(255,255,255,.12)` |
| `--ha-card-box-shadow` | `inset 0 1px 0 rgba(255,255,255,.7), 0 20px 40px -20px rgba(0,0,0,.6)` | `inset 0 1px 0 rgba(255,255,255,.22), 0 20px 40px -20px rgba(0,0,0,.6)` |
| `--card-background-color` | `#f9f9fb` | `#121318` |
| `--primary-background-color` | `#e7e9ee` | `#0b0e14` |
| `--secondary-background-color` | `#f9f9fb` | `#121318` |
| `--rgb-card-background-color` | `249, 249, 251` | `18, 19, 24` |
| `--rgb-primary-color` | `16, 20, 27` | `233, 237, 245` |
| `--text-primary-color` | `#ffffff` | `#10141b` |
| `--primary-text-color` | `#10141b` | `#f4f6fa` |
| `--rgb-primary-text-color` | `16, 20, 27` | `244, 246, 250` |
| `--secondary-text-color` | `rgba(16,20,27,.62)` | `rgba(235,240,248,.78)` |
| `--disabled-text-color` | `rgba(16,20,27,.5)` | `rgba(244,246,250,.5)` |
| `--divider-color` | `rgba(0,0,0,.1)` | `rgba(255,255,255,.09)` |
| `--state-icon-color` | `rgba(16,20,27,.62)` | `rgba(235,240,248,.78)` |
| `--state-inactive-color` | `rgba(16,20,27,.62)` | `rgba(235,240,248,.78)` |
| `--state-unavailable-color` | `rgba(16,20,27,.5)` | `rgba(244,246,250,.5)` |
| `--rgb-accent-color` | `16, 20, 27` | `233, 237, 245` |
| `--rgb-warning-color` | `180, 83, 9` | `250, 204, 21` |
| `--rgb-error-color` | `220, 38, 38` | `248, 113, 113` |
| `--rgb-success-color` | `100, 116, 139` | `213, 220, 230` |
| `--rgb-info-color` | `100, 116, 139` | `213, 220, 230` |
| `--ha-switch-checked-background-color` | `var(--primary-color)` → `#10141b` | `var(--primary-color)` → `#e9edf5` |
| `--ha-switch-checked-border-color` | `var(--primary-color)` → `#10141b` | `var(--primary-color)` → `#e9edf5` |
| `--ha-switch-checked-thumb-background-color` | `var(--text-primary-color)` → `#ffffff` | `var(--text-primary-color)` → `#10141b` |
| `--ha-switch-checked-thumb-border-color` | `var(--text-primary-color)` → `#ffffff` | `var(--text-primary-color)` → `#10141b` |
