# Papilio Helpers guide

Work with object mapping, sequences, input validators, settings, module discovery and explicit thread or process execution.

```python
from papilio_helpers import seq

assert list(seq.unique([1, 1, 2])) == [1, 2]
```

## Guides

- [Asyncio workers](asyncio.md)
- [Discovery](discovery.md)
- [Dishka](dishka.md)
- [Object mapping](mapper.md)
- [Moving from Papilio Tools](migration.md)
- [Seq](seq.md)
- [Settings](settings.md)
- [Validators](validators.md)

## Optional dependencies

- `pydantic` — `pydantic>=2.11,<3`
- `msgspec` — `msgspec>=0.23,<1`
- `extensions` — `typing-extensions>=4.5,<5`
- `process` — `anyio>=4.4,<5`
- `settings` — `pydantic-settings>=2.8,<3`
- `settings-dishka` — `papilio-helpers[settings]`, `dishka>=1.8,<2`
- `settings-yaml` — `papilio-helpers[settings]`, `PyYAML>=6,<7`
