# Architecture Decision Records

One short record per significant decision (README §8.2). Template:

```markdown
# NNN. Title

- Status: proposed | accepted | superseded by NNN
- Date: YYYY-MM-DD

## Context
## Decision
## Alternatives considered
## Consequences
```

| ADR | Decision | Status |
|---|---|---|
| [001](001-streamlit-ui.md) | Streamlit for the UI | Accepted |
| [002](002-sqlite.md) | SQLite for persistence | Accepted |
| [003](003-pulp-highs-cbc.md) | PuLP with HiGHS, CBC as fallback | Accepted |
| [004](004-no-scraping.md) | No retailer scraping | Accepted |
| [005](005-functional-core.md) | Functional core with no I/O | Accepted |
| [006](006-integer-minor-units.md) | Prices stored as integer minor units | Accepted |
| [007](007-docs-site.md) | Documentation site with Zensical on GitHub Pages | Accepted |
| [008](008-remote-access-tailscale.md) | Access from other devices through Tailscale, not public hosting | Accepted |
