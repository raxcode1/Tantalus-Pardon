"""The Streamlit entry point runs without errors and always shows the health disclaimer."""

from pathlib import Path

from streamlit.testing.v1 import AppTest

import tantalus

APP = Path(tantalus.__file__).parent / "app" / "streamlit_app.py"


def test_app_runs_and_shows_health_disclaimer() -> None:
    at = AppTest.from_file(str(APP)).run(timeout=30)
    assert not at.exception
    assert any("not** medical or dietetic advice" in w.value for w in at.warning)
