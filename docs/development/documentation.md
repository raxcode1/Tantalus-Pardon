# Documentation

This site is written in Markdown in the `docs/` folder, built with
[Zensical](https://zensical.org/) and published to GitHub Pages automatically.

## Preview locally

```bash
uv run --group docs zensical serve
```

Open <http://localhost:8000>. The page reloads as you save files.

## How it is published

Every push to `master` that changes `docs/`, `zensical.toml` or the dependencies runs the
**Documentation** workflow (`.github/workflows/docs.yml`). It builds the site in strict mode
and publishes it at <https://raxcode1.github.io/Tantalus-Pardon/>. Pull requests only check that
the site builds.

Run the same strict build locally before pushing:

```bash
uv run --group docs zensical build --clean --strict
```

## Keeping the docs current

The documentation grows with the code. When a feature ships, in the same pull request:

1. Update its status in the [feature status table](../index.md#feature-status).
2. On its user-guide page, replace the **"Planned"** note with real steps, and add a screenshot
   if the feature has a screen (save images in `docs/assets/`, using fictional data only).
3. Update [Configuration](../reference/configuration.md) if a setting was added or changed.
4. Add a line to the [work log](../log.md).
5. Record significant technical choices as a new [ADR](../decisions/README.md) and add it to
   the `nav` in `zensical.toml`.

!!! warning "README.md is the design specification"
    The repository's `README.md` is the binding design document, and these docs don't replace
    it. Where the implementation has to differ from it, record the difference in an ADR.

## Adding a page

1. Create the Markdown file under `docs/`.
2. Add it to `nav` in `zensical.toml`. Pages left out of `nav` don't appear in the menu.
3. Run the strict build to catch broken links.
