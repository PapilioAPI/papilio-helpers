# Papilio Helpers guide

Work with sequences, input validators, settings, module discovery and explicit thread or process execution.

```python
from papilio_helpers import seq

assert list(seq.unique([1, 1, 2])) == [1, 2]
```

## Guides

- [Asyncio workers](asyncio.md)
- [Discovery](discovery.md)
- [Dishka](dishka.md)
- [Moving from Papilio Tools](migration.md)
- [Seq](seq.md)
- [Settings](settings.md)
- [Validators](validators.md)

## Optional dependencies

- `process` — `anyio>=4.4,<5`
- `settings` — `pydantic-settings>=2.8,<3`
- `settings-dishka` — `papilio-helpers[settings]`, `dishka>=1.8,<2`
- `settings-yaml` — `papilio-helpers[settings]`, `PyYAML>=6,<7`
