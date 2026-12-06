@echo off
rem Starts the Tantalus-Pardon app on http://localhost:8501 (this computer only).
rem Other devices reach it through Tailscale Serve: see docs/getting-started/other-devices.md
cd /d "%~dp0.."
where uv >nul 2>nul
if %errorlevel%==0 (set "UV=uv") else (set "UV=py -m uv")
echo Starting Tantalus-Pardon on http://localhost:8501 ... close this window to stop it.
%UV% run streamlit run src\tantalus\app\streamlit_app.py --server.headless true
