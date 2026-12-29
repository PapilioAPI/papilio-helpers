<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Helpers">
  </picture>
  <h1>Papilio Helpers</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-helpers/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-helpers/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-helpers?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-helpers/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-helpers/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-helpers/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-helpers/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-helpers/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-helpers/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-helpers/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-helpers/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Map records to Python objects, filter sequences and load application settings. The base install handles sequences and dataclasses without a validation framework.

## Installation

```sh
python -m pip install papilio-helpers
```

## Quickstart

Keep paid orders, select their IDs and collect pairs lazily. The last batch contains just ord-04.

```python
from papilio_helpers import seq

orders = [
    ("ord-01", True),
    ("ord-02", False),
    ("ord-03", True),
    ("ord-04", True),
]
ready = seq.iter(orders).filter(lambda order: order[1])
ids = ready.map(lambda order: order[0])
batches = ids.chunk(2)
for batch in batches:
    print(batch)
```

## Map records

Build a [converter](https://github.com/PapilioAPI/papilio-helpers/blob/main/docs/mapper.md) once and reuse it for each record. Mapping into a dataclass works with the base installation.

```python
from dataclasses import dataclass

from papilio_helpers.mapper import to

@dataclass
class Row:
    id: int

read = to(Row)
assert read({"id": 7}) == Row(7)
```

## Optional features

| Task | Install |
| --- | --- |
| Typed dictionaries, dataclasses and sequence operations | `Base` |
| Map Pydantic models | `pydantic` |
| Map msgspec structs | `msgspec` |
| Load typed settings from YAML | `settings-yaml` |
| Register settings in Dishka | `settings-dishka` |
| Run work in a separate process | `process` |

Use `extensions` for additional typing helpers and `settings` for environment variables.

```sh
python -m pip install "papilio-helpers[process]"
```

## Guides

- [Asyncio workers](https://github.com/PapilioAPI/papilio-helpers/blob/main/docs/asyncio.md)
- [Discovery](https://github.com/PapilioAPI/papilio-helpers/blob/main/docs/discovery.md)
- [Dishka](https://github.com/PapilioAPI/papilio-helpers/blob/main/docs/dishka.md)
- [Object mapping](https://github.com/PapilioAPI/papilio-helpers/blob/main/docs/mapper.md)
- [Moving from Papilio Tools](https://github.com/PapilioAPI/papilio-helpers/blob/main/docs/migration.md)

## Related packages

[`papilio-cli`](https://github.com/PapilioAPI/papilio-cli) · [`papilio-locale`](https://github.com/PapilioAPI/papilio-locale) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-helpers/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-helpers/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-helpers/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-helpers/blob/main/SECURITY.md)
