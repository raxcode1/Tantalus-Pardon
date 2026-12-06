# 001. Streamlit for the UI

- Status: accepted
- Date: 2026-12-06

## Context
One developer has four weeks. The prototype needs forms, tables and interactive charts to run a
validation experiment, not a polished product.

## Decision
Build the UI in Streamlit, in the same Python codebase as the core.

## Alternatives considered
FastAPI + React: a second stack and language would use an estimated 30–40% of the time box.

## Consequences
Fast delivery and one language. Limited layout control and a rerun-on-interaction model, which
is acceptable for a single-user prototype. A FastAPI + PWA front end stays on the roadmap
(README §16).
