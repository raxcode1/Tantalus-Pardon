# 007. Documentation site with Zensical on GitHub Pages

- Status: accepted
- Date: 2026-12-06

## Context
Users need a how-to guide that grows with the code and can be read online from the GitHub
repository. The repository is public, so GitHub Pages hosting costs nothing (budget ≤ USD
10/month). The README is the design specification and stays unchanged; the user
documentation is separate.

## Decision
Write the docs in Markdown under `docs/`, build them with **Zensical** and deploy them to GitHub
Pages from a GitHub Actions workflow on every push to `master`. Zensical is a development
dependency group (`uv run --group docs`), pinned in `uv.lock`.

## Alternatives considered
- **Material for MkDocs:** the most widely used Python docs theme, but in maintenance mode
  since November 2025, with new development moved to Zensical by the same team.
- **Plain Jekyll from `/docs`:** needs no build step, but has weaker navigation and search, and
  math and diagrams need more manual setup.
- **GitHub wiki:** not versioned with the code and not reviewable in pull requests.

## Consequences
- The docs live next to the code and are reviewed in the same pull requests.
- Zensical is young (0.1.x). If it breaks, the Markdown sources stay portable: they use only
  the Python-Markdown extensions that Material for MkDocs also supports, so switching back means
  rewriting only `zensical.toml` as `mkdocs.yml`.
- GitHub Pages must be set to the "GitHub Actions" source once in the repository settings.
