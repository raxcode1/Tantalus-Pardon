# 004. No retailer scraping

- Status: accepted
- Date: 2026-12-06

## Context
Price data is the main risk (README §14, R1). Scraping looks like a shortcut.

## Decision
Do no automated collection from retailer websites. Prices come from receipts, manual entry, CSV
import and, optionally, the Open Prices API.

## Alternatives considered
Retailer scrapers: often prohibited by Terms of Service, legally uncertain (e.g. EU database
rights), brittle, and could use up the whole time box.

## Consequences
Coverage is limited by manual effort, which H3 measures explicitly. Any future data partnership
goes through official channels (README §15).
