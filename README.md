<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Helpers">
  </picture>
  <h1>Papilio Helpers</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Work with sequences, input validators, settings, module discovery and explicit thread or process execution.

## Local installation

Development checkout · Python >=3.11. Place the matching Papilio wheels in a sibling `wheels/` directory when installing local dependencies.

```sh
python -m pip install --find-links ../wheels .
```

## Example

```python
from papilio_helpers import seq

assert list(seq.unique([1, 1, 2])) == [1, 2]
```

## Optional features

`process`, `settings`, `settings-dishka`, `settings-yaml`
