<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Helpers">
  </picture>
  <h1>Papilio Helpers</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Work with sequences, input validators, settings, module discovery and explicit thread or process execution.

Select a sequence operation, validator or discovery tool directly. Settings loaders and process execution each have their own extra.

## Install from source

Development build • Python >=3.11. Run in a virtual environment from the repository root.

```sh
python -m pip install .
```

## Example

```python
from papilio_helpers import seq

assert list(seq.unique([1, 1, 2])) == [1, 2]
```

## Optional features

`process`, `settings`, `settings-dishka`, `settings-yaml`

Example installation

```sh
python -m pip install ".[process]"
```

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-helpers/issues)
