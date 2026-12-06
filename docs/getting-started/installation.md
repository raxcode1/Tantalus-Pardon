# Installation

Tantalus-Pardon runs locally on your own computer. It has no server and no account, and
your data stays in a single file on your disk.

## Prerequisites

| You need | Why | Get it |
|---|---|---|
| Python 3.12 or newer | The app is written in Python | [python.org](https://www.python.org/downloads/) |
| uv | Installs exactly the right package versions | [docs.astral.sh/uv](https://docs.astral.sh/uv/getting-started/installation/) |
| git | Downloads the project | [git-scm.com](https://git-scm.com/downloads) |
| A free FoodData Central API key *(optional for now)* | Looks up nutrition data from week 1 onwards | [Sign up](https://fdc.nal.usda.gov/api-key-signup) |

### Installing uv

=== "Windows (PowerShell)"

    ```powershell
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```

=== "macOS / Linux"

    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

=== "With pip"

    ```bash
    python -m pip install --user uv
    ```

!!! tip "`uv` is not recognized?"
    If you installed uv with pip and the terminal says `uv` is not recognized, the folder that
    pip put it in is not on your `PATH`. Either add it, or run uv through Python instead: put
    `py -m uv` (Windows) or `python -m uv` in place of `uv` in every command in these docs,
    for example `py -m uv sync`.

## Download and install

Clone the repository:

```bash
git clone https://github.com/raxcode1/Tantalus-Pardon.git
cd Tantalus-Pardon
```

Install the dependencies. uv picks a suitable Python version and creates a private
environment in `.venv/`:

```bash
uv sync
```

## Configure secrets

Copy the example settings file:

=== "Windows (PowerShell)"

    ```powershell
    Copy-Item .env.example .env
    ```

=== "macOS / Linux"

    ```bash
    cp .env.example .env
    ```

Then open `.env` in a text editor and set your API key. `DEMO_KEY` is enough for
occasional testing. The settings are described in [Configuration](../reference/configuration.md).

!!! danger "Never share `.env`"
    `.env` holds your personal keys. It is excluded from git and must never be committed,
    pasted into an issue or sent to anyone.

## Check the installation

```bash
uv run pytest
```

All tests should pass. Next: [First run](first-run.md).
