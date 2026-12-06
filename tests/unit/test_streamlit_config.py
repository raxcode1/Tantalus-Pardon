"""Guard the privacy settings in .streamlit/config.toml (README §15, ADR 008)."""

import tomllib
from pathlib import Path

CONFIG = Path(__file__).resolve().parents[2] / ".streamlit" / "config.toml"


def _config() -> dict:
    with CONFIG.open("rb") as f:
        return tomllib.load(f)


def test_app_listens_on_this_computer_only() -> None:
    # Remote devices go through Tailscale Serve, which forwards to localhost.
    assert _config()["server"]["address"] in {"localhost", "127.0.0.1"}


def test_streamlit_telemetry_is_off() -> None:
    assert _config()["browser"]["gatherUsageStats"] is False
