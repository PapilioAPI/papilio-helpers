<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Helpers">
  </picture>
  <h1>Papilio Helpers</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

کار با دنباله‌ها، اعتبارسنجی، تنظیمات، کشف ماژول‌ها و اجرای کار در ترد یا پردازش.

## نصب محلی

این نسخه در حال توسعه است. برای نصب وابستگی‌های داخلی، بسته‌های Wheel هم‌نسخه را در پوشهٔ `wheels/` کنار مخزن قرار دهید.

```sh
python -m pip install --find-links ../wheels .
```

## نمونه

```python
from papilio_helpers import seq

assert list(seq.unique([1, 1, 2])) == [1, 2]
```

## امکانات اختیاری

`process`, `settings`, `settings-dishka`, `settings-yaml`
