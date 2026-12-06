# 008. Access from other devices through Tailscale, not public hosting

- Status: accepted
- Date: 2026-12-06

## Context
The owner needs to use the app from a phone and other devices, not only from the computer it
is installed on. GitHub Pages only hosts static files, so it can't run the Streamlit app.
README §15 requires personal data to stay in a local file with no telemetry, and says a public
deployment may contain only fictional demo data. ADR 002 assumes one user and a local SQLite
file. The budget is ≤ USD 10/month.

## Decision
Keep the app and its database on the owner's computer. Reach it from other devices through
**Tailscale Serve** (`tailscale serve --bg 8501`), which shares it over HTTPS with devices
signed in to the owner's own Tailscale account (the "tailnet") only. Streamlit listens on
`localhost` only, and its usage statistics are off (`.streamlit/config.toml`, enforced by
`tests/unit/test_streamlit_config.py`).

## Alternatives considered
- **Streamlit Community Cloud plus a hosted Postgres database:** free and needs no install on
  the devices. But Community Cloud's disk doesn't survive restarts, so receipts would have to
  move to a third-party database, against §15 and ADR 002. Free accounts also have a limited
  private-app quota, and idle apps go to sleep.
- **Small VPS with Docker, HTTPS and a password:** always on, a few dollars a month. But it
  adds server maintenance (updates, backups, hardening) to a one-person, four-week time box
  (risk R6).
- **Home Wi-Fi only (listen on all interfaces):** free, but works only at home, and it also
  exposes the app to anyone on whatever network the computer joins.

## Consequences
- Free, no code changes, and the data never leaves the owner's computer.
- The computer must be on, awake and running the app (`scripts/start-app.cmd`, optionally
  started at login).
- Every device needs the Tailscale app, signed in to the same account.
- Not yet verified: that Streamlit's WebSocket connection works through Serve (Tailscale's
  docs describe Serve as an HTTP reverse proxy but don't mention WebSockets). Check this on
  first setup.
- The Docker image (Week 4) must override the address (`--server.address 0.0.0.0`) inside the
  container, because `localhost` there is unreachable from the host.
- A hosted, multi-device product remains on the roadmap (README §16: FastAPI + PWA,
  PostgreSQL, authentication) if the validation says to proceed.
