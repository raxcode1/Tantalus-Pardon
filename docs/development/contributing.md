# Contributing

The full design specification (scope, mathematical models, architecture, delivery plan) is the
[README on GitHub](https://github.com/raxcode1/Tantalus-Pardon#readme). This page covers the
day-to-day workflow.

## Set up

Follow [Installation](../getting-started/installation.md), then install the git hooks once:

```bash
uv run pre-commit install
```

The hooks run Ruff (lint and format) and basic file checks on every commit.

## Checks

Run all checks before pushing:

```bash
uv run pytest && uv run ruff check . && uv run ruff format --check . && uv run mypy src/tantalus
```

| Check | What it enforces |
|---|---|
| `pytest` | Unit, property-based and architecture tests |
| `ruff check` / `ruff format` | Linting and formatting |
| `mypy` | Types; strict on `estimate`, `optimize`, `simulate`, `analytics` |
| `tests/unit/test_architecture.py` | The calculation core never imports database, network or UI code, and services never import the app |

## Code layout

```text
src/tantalus/
├── domain/      entities
├── ingest/      all file and API input
├── estimate/    ┐
├── optimize/    │ functional core: pure Python, no I/O
├── simulate/    │
├── analytics/   ┘
├── services/    orchestration: load data → call core → save results
└── app/         Streamlit UI
```

Dependencies point one way: `app → services → core`.

## Conventions

- **Commits:** [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`,
  `test:`, `docs:`, `refactor:`).
- **Branches:** short-lived feature branches merged into `master`, which must always run.
- **Money:** integer minor units (cents) in storage, `Decimal` at the edges, floats only inside
  numerical code ([ADR 006](../decisions/006-integer-minor-units.md)).
- **Randomness:** never use the global random generator. Pass a `numpy.random.Generator`
  built from an explicit seed.
- **Dates:** ISO 8601, timezone-aware wherever a time is stored.
- **Secrets:** only in `.env`, never in code, configuration or commits.

## Definition of done

A feature is done when:

- [ ] its code is in the right layer, and core functions have type annotations;
- [ ] tests cover the normal path, edge cases and at least one failure case;
- [ ] all checks pass;
- [ ] it is reachable from the UI, and errors appear as readable messages;
- [ ] **the documentation is updated**: see [Documentation](documentation.md).
