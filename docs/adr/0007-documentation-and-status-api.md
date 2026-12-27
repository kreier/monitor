# ADR 0007: Public Documentation (MkDocs Material) and `status-api` Endpoint

- **Status**: Proposed
- **Date**: 2026-12-27

## Context

`monitor` needs two strictly separated web surfaces:

1. **Private LAN Web UI** (`:8080` inside the Docker container on Synology DS216+II) for managing email credentials, API targets, schedules, and monthly PDF reports.
2. **Public GitHub Pages site** (`https://kreier.github.io/monitor/`) for architecture documentation, ADRs, roadmap, Synology setup guides, and a standardized machine-readable build status endpoint (`/api/v1/status.json`) conforming to [`kreier/status-api`](https://github.com/kreier/status-api).

## Decision

1. **Static documentation generator**: Use **MkDocs Material** (`mkdocs.yml`) compiling Markdown files from `docs/` into `./site`.
2. **Centralized status endpoint**: In `.github/workflows/deploy-pages.yml`:
   - Check out with full Git history (`actions/checkout@v7` with `fetch-depth: 0`) so `kreier/status-api` can compute `created_at`, `last_commit`, `commit_count`, tags, and top languages accurately on this SHA-256 repository.
   - Run `mkdocs build --strict` to produce `./site`.
   - Invoke the composite action `kreier/status-api/.github/actions/generate-status@main` with `site_dir: ./site`, `build_type: mkdocs`, and `source_path: docs` to generate `./site/api/v1/status.json`.
   - Publish `./site` via `actions/upload-pages-artifact@v5` and `actions/deploy-pages@v5`.

## Consequences

- **Pros**: Zero private runtime state ever touches GitHub Pages; ADRs and deployment guides are searchable and support Mermaid diagrams; `/monitor/api/v1/status.json` automatically participates in the `kreier.github.io` status inventory (and can be monitored by `monitor` itself).
- **Cons**: GitHub Pages must be set to **Build and deployment → Source: GitHub Actions** in repository settings once.
