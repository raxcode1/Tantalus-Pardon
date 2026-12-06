# 005. Functional core with no I/O

- Status: accepted
- Date: 2026-12-06

## Context
Optimization and statistics must be fast to test and reproducible (README §6).

## Decision
`estimate`, `optimize`, `simulate` and `analytics` are pure Python: plain data in, results out,
with no database, network or Streamlit imports. Dependencies point one way:
`app → services → core`. All I/O goes through `ingest` and `db`.

## Alternatives considered
Logic mixed into UI callbacks: quicker at first, but hard to test and impossible to reproduce.

## Consequences
`tests/unit/test_architecture.py` enforces the import rules on every test run. Each computed
result records its parameters, guideline version, data snapshot and seed.
