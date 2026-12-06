# First run

## Start the app

From the project folder:

```bash
uv run streamlit run src/tantalus/app/streamlit_app.py
```

Your browser opens at <http://localhost:8501>. If it doesn't, open that address yourself.
To stop the app, press ++ctrl+c++ in the terminal.

On Windows you can instead double-click `scripts/start-app.cmd` in the project folder.

!!! tip "Using a phone or another device?"
    See [Use it from your phone and other devices](other-devices.md).

## What you will see today

The app currently shows the welcome screen and the health disclaimer. Data entry, the
optimizer and analytics are added week by week. The [feature status table](../index.md#feature-status)
shows what is available.

## What to do now

The single most useful thing you can do today is **keep every grocery receipt** and record
it in the price CSV. The experiment that decides whether this project is worth continuing
needs at least four weeks of real purchases, and that clock starts on day one. See
[Recording prices](../user-guide/recording-prices.md).

## Load the demo data

!!! note "Planned, Week 1"
    A demo dataset with fictional stores and products will let you try every feature without
    entering your own data:

    ```bash
    uv run python -m tantalus.ingest.seed
    ```

    This command doesn't exist yet.
