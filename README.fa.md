<div align="center" dir="rtl">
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
    <a href="https://github.com/PapilioAPI/papilio-helpers/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-helpers/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-helpers/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-helpers/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-helpers/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-helpers/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

داده‌های ورودی را به مدل تبدیل کنید، از یک دنباله مقادیر یکتا بگیرید یا تنظیمات برنامه را بخوانید. برای نگاشت به `dataclass` و کار با دنباله‌ها نصب پایه کافی است.

## نصب

<div dir="ltr">

```sh
python -m pip install papilio-helpers
```

</div>

## نمونهٔ استفاده

سفارش‌های پرداخت‌شده را انتخاب و شناسه‌ها را در دسته‌های دوتایی بخوانید. آخرین دسته فقط ord-04 را دارد.

<div dir="ltr">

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

</div>

## نگاشت داده‌ها

برای نگاشت رکوردها [تبدیل‌گر](https://github.com/PapilioAPI/papilio-helpers/blob/main/docs/mapper.md) را یک بار بسازید و برای هر ورودی از آن استفاده کنید. نگاشت به دیتاکلاس پایتون به نصب افزونه نیاز ندارد.

<div dir="ltr">

```python
from dataclasses import dataclass

from papilio_helpers.mapper import to

@dataclass
class Row:
    id: int

read = to(Row)
assert read({"id": 7}) == Row(7)
```

</div>

## امکانات اختیاری

| کاربرد | افزونه |
| --- | --- |
| دیتاکلاس، دیکشنری و دنباله‌ها | `نصب پایه` |
| نگاشت مدل‌های پایدانتیک | `pydantic` |
| نگاشت ساختارهای msgspec | `msgspec` |
| خواندن تنظیمات از YAML | `settings-yaml` |
| ثبت تنظیمات در Dishka | `settings-dishka` |
| اجرای کار در فرایند جدا | `process` |

برای امکانات تایپ از `extensions` و برای متغیرهای محیطی از `settings` استفاده کنید.

<div dir="ltr">

```sh
python -m pip install "papilio-helpers[process]"
```

</div>

## راهنماهای کاربردی

- [Asyncio workers](https://github.com/PapilioAPI/papilio-helpers/blob/main/docs/asyncio.md)
- [Discovery](https://github.com/PapilioAPI/papilio-helpers/blob/main/docs/discovery.md)
- [Dishka](https://github.com/PapilioAPI/papilio-helpers/blob/main/docs/dishka.md)
- [Object mapping](https://github.com/PapilioAPI/papilio-helpers/blob/main/docs/mapper.md)
- [Moving from Papilio Tools](https://github.com/PapilioAPI/papilio-helpers/blob/main/docs/migration.md)

## بسته‌های مرتبط

[`papilio-cli`](https://github.com/PapilioAPI/papilio-cli) · [`papilio-locale`](https://github.com/PapilioAPI/papilio-locale) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-helpers/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-helpers/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-helpers/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-helpers/blob/main/SECURITY.md)

</div>
