<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio Helpers">
  </picture>
  <h1>Papilio Helpers</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

نگاشت اشیا، کار با دنباله‌ها، اعتبارسنجی، تنظیمات، کشف ماژول‌ها و اجرای کار در ترد یا پردازش.

ابزار دنباله، اعتبارسنجی یا کشف ماژول را مستقیماً فراخوانی کنید. بارگذاری تنظیمات و اجرای پردازش هرکدام افزونهٔ خود را دارند.

## نصب از کد محلی

پایتون >=3.11 · دستور را از ریشهٔ مخزن در یک محیط مجازی اجرا کنید.

```sh
python -m pip install .
```

## نمونه

```python
from papilio_helpers import seq

assert list(seq.unique([1, 1, 2])) == [1, 2]
```

برای نگاشت رکوردها [تبدیل‌گر](docs/mapper.md) را یک بار بسازید و برای هر ورودی از آن استفاده کنید. نگاشت به دیتاکلاس پایتون به نصب افزونه نیاز ندارد.

```python
from dataclasses import dataclass

from papilio_helpers.mapper import to


@dataclass
class Row:
    id: int


read = to(Row)
assert read({"id": 7}) == Row(7)
```

## امکانات اختیاری

`pydantic`, `msgspec`, `extensions`, `process`, `settings`, `settings-dishka`, `settings-yaml`

نمونهٔ نصب

```sh
python -m pip install ".[process]"
```

## بسته‌های مرتبط

[`papilio-cli`](https://github.com/PapilioAPI/papilio-cli) · [`papilio-locale`](https://github.com/PapilioAPI/papilio-locale) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-helpers/issues)
