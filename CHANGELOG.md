# Changelog

## Unreleased

- Bring `to` into `papilio_helpers.mapper` with optional Pydantic, msgspec and typing extensions support.
- Filter literal filenames during directory traversal and preserve root order.
- Share lazy batching across sequences and workers. Each public operation
  checks its own size or concurrency limit once.
- Consolidate batch matching, settings sources and type aliases.
  See the [import changes](docs/migration.md#shorter-imports).
