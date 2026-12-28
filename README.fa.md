<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Helpers">
  </picture>
  <h1>Papilio Helpers</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

کار با دنباله‌ها، اعتبارسنجی، تنظیمات، کشف ماژول‌ها و اجرای کار در ترد یا پردازش.

ابزار دنباله، اعتبارسنجی یا کشف ماژول را مستقیماً فراخوانی کنید. بارگذاری تنظیمات و اجرای پردازش هرکدام افزونهٔ خود را دارند.

## نصب از سورس

نسخهٔ توسعه • پایتون >=3.11. در محیط مجازی و از ریشهٔ مخزن اجرا کنید.

```sh
python -m pip install .
```

## نمونه

```python
from papilio_helpers import seq

assert list(seq.unique([1, 1, 2])) == [1, 2]
```

## امکانات اختیاری

`process`, `settings`, `settings-dishka`, `settings-yaml`

نمونهٔ نصب

```sh
python -m pip install ".[process]"
```

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-helpers/issues)
