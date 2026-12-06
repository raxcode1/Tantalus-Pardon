# 002. SQLite for persistence

- Status: accepted
- Date: 2026-12-06

## Context
Single user, single process, local and private data (README §15), budget ≤ USD 10/month.

## Decision
Store all data in one SQLite file through SQLModel.

## Alternatives considered
PostgreSQL: it brings operations overhead (server, backups, credentials) with no benefit at this
scale.

## Consequences
No server and no cost, and data stays local. Going through SQLModel/SQLAlchemy keeps a later
move to PostgreSQL straightforward.
