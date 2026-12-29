<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio Helpers">
  </picture>
  <h1>Papilio Helpers</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Work with object mapping, sequences, input validators, settings, module discovery and explicit thread or process execution.

Select a sequence operation, validator or discovery tool directly. Settings loaders and process execution each have their own extra.

## Install from a checkout

Python >=3.11 · Run from the repository root in a virtual environment.

```sh
python -m pip install .
```

## Example

```python
from papilio_helpers import seq

assert list(seq.unique([1, 1, 2])) == [1, 2]
```

Build a [converter](docs/mapper.md) once and reuse it for each record. Mapping into a dataclass works with the base installation.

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

`pydantic`, `msgspec`, `extensions`, `process`, `settings`, `settings-dishka`, `settings-yaml`

Example installation

```sh
python -m pip install ".[process]"
```

## Related packages

[`papilio-cli`](https://github.com/PapilioAPI/papilio-cli) · [`papilio-locale`](https://github.com/PapilioAPI/papilio-locale) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-helpers/issues)
