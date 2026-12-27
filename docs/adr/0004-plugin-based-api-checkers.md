# ADR 0004: Extensible Plugin-Based API Checkers

- **Status**: Proposed
- **Date**: 2026-12-27

## Context

Beyond email checks, `monitor` will query public APIs for a growing list of projects. Initial examples include:

- `kreier/solar` — update timestamp and energy metrics for the **PhuMy** station.
- `kreier/todo` — count of currently open tasks and last updated timestamp.
- `photo-gc.web.app` / `kreier/bilder` — number of pictures, events, database size, and last edit timestamp.

Exact response schemas are still evolving and more repositories will be added later.

## Decision

1. Define a minimal `BaseChecker` interface (`src/monitor/checkers/base.py`) returning a normalized `CheckResult`:
   - `source_name`, `checker_type`, `status` (`ok` | `error`), `checked_at`, `metrics` (JSON-serializable dict), `error_message` (optional), and `raw_summary` (optional).
2. Store check results in SQLite as timestamped rows with a JSON `metrics` column so new fields require **no schema migrations**.
3. Provide two tiers of checkers:
   - **Generic HTTP JSON checker** (`http_json`): fetches a URL and extracts configured key paths via dotted notation (e.g., `station.phumy.energy_kwh`).
   - **Dedicated adapters** (added iteratively as each API stabilizes): e.g., `solar_phumy`, `todo_status`, `photo_gallery`.
4. Register checkers by string key in a central registry so the scheduler and Web UI can discover available checker types dynamically.

## Consequences

- **Pros**: Easy to add new APIs later without rewriting the database, scheduler, or PDF generator. Each checker can be unit-tested independently with mocked JSON payloads.
- **Cons**: Generic dotted-path extraction works for flat/nested JSON objects, while complex aggregations (e.g., summing paginated lists) will still warrant a dedicated adapter.
