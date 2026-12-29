# Moving from Papilio Tools

Use `papilio_helpers` for sequences, settings, discovery, validators and asynchronous helpers.
Import `to` from [`papilio_helpers.mapper`](mapper.md) for object mapping. Replace the former `mappilio` dependency with `papilio-helpers` and keep any selected `msgspec`, `pydantic` or `extensions` extras.
Import `SortDirection` from `papilio_helpers.types`.
Use `papilio_files.validation.aio.FilePolicy` for asynchronous upload streams.
Numeric arrays and relational operations are independent packages named `numpilio` and `wings`.

## Shorter imports

The public imports below work across both layouts. Update direct references
to the former type submodules and the Dishka provider before upgrading.

| Former module | Current module |
| --- | --- |
| `papilio_helpers.types.common` | `papilio_helpers.types` |
| `papilio_helpers.types.files` | `papilio_helpers.types` |
| `papilio_helpers.types.numbers` | `papilio_helpers.types` |
| `papilio_helpers.types.sorting` | `papilio_helpers.types` |
| `papilio_helpers.settings.dishka.provider` | `papilio_helpers.settings.dishka` |
