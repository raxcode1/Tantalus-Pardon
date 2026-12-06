# Configuration

## Environment settings (`.env`)

Created by copying `.env.example` (see [Installation](../getting-started/installation.md#configure-secrets)).

| Variable | Default | Meaning |
|---|---|---|
| `FDC_API_KEY` | `DEMO_KEY` | Your USDA FoodData Central API key, used to look up nutrition data. `DEMO_KEY` has a low request limit |
| `TANTALUS_DB_PATH` | `data/tantalus.db` | Where the local database file is stored, relative to the project folder |

!!! note
    The app starts reading these settings when the data features arrive in Week 1.

## App server settings (`.streamlit/config.toml`)

| Setting | Value | Why |
|---|---|---|
| `server.address` | `localhost` | The app is reachable only from this computer. Other devices go through Tailscale ([guide](../getting-started/other-devices.md)) |
| `server.port` | `8501` | The port that `tailscale serve --bg 8501` shares |
| `browser.gatherUsageStats` | `false` | No telemetry |

!!! warning
    Don't change `server.address` to `0.0.0.0`: that would expose the app to everyone on the same network. A test fails if the privacy settings are changed.

## Dietary guidelines (`config/guidelines.yaml`)

!!! note "Planned, Week 2"
    The nutrition rules live in a versioned file, `config/guidelines.yaml`. Each rule records
    its source and the date the source was checked. The file's version is saved with every
    plan, so any plan can be reproduced later.

    The app checks the file when it starts. If the file is invalid, the app **stops with a
    clear error** instead of quietly falling back to defaults.

## Household settings

!!! note "Planned, Week 1–2"
    Set in the app: household members (adults) and their daily energy targets, planning
    horizon, value of time, cost per km and the maximum number of stores per week.
