# 003. PuLP with HiGHS, CBC as fallback

- Status: accepted
- Date: 2026-12-06

## Context
The basket model (README §5.1) is a MILP with a few thousand variables at most, and it must
solve within 30 s.

## Decision
Model with PuLP. Solve with HiGHS (via `highspy`) and fall back to CBC. PuLP 4 no longer bundles
CBC, so both solvers are installed through the `pulp[highs,cbc]` extras.

## Alternatives considered
Google OR-Tools (steeper learning curve for algebraic modelling); commercial solvers (cost and
licensing).

## Consequences
Readable algebraic models, free solvers, and solvers can be swapped without code changes.
Always report solver status and the MIP gap reached.
