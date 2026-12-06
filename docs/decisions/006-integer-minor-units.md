# 006. Prices stored as integer minor units

- Status: accepted
- Date: 2026-12-06

## Context
Binary floating point can't represent most decimal amounts exactly, so money arithmetic on
floats drifts.

## Decision
Store prices as integers in minor units (e.g. cents). Use `Decimal` at the edges (parsing and
display) and floats only inside numerical code (optimization, statistics).

## Alternatives considered
Floats everywhere: simpler, but rounding errors appear in totals and comparisons.

## Consequences
Conversions happen in clearly defined places. A currency's minor-unit exponent must be known
(one currency per household, README §2.2).
