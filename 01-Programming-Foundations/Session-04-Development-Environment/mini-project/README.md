# پروژه عملی — Environment Doctor

[جزوه اصلی](../README.md) · [کد پروژه](environment_doctor.py) · [تست‌ها](test_environment_doctor.py)

## صورت مسئله

دانشجو می‌گوید «پایتون نصب شده اما import کار نمی‌کند». پیش از نصب دوباره باید اطلاعات تشخیصی معتبر داشته باشیم. ابزار کوچک CLI بنویسید که نسخه واقعی مفسر، مسیر اجرایی، پوشه کاری، پلتفرم، وضعیت venv و وجود چند ابزار اختیاری را بررسی کند. این ابزار فقط خواندنی است: نه چیزی نصب می‌کند، نه PATH را تغییر می‌دهد، نه فرمان‌های خارجی را اجرا می‌کند، نه تمام environment را چاپ می‌کند.

## قرارداد ورودی و خروجی

- `--expected 3.14`: نسخه major.minor هدف؛ patch اهمیتی ندارد. پیش‌فرض 3.14 است.
- `--require-venv`: در صورت درخواست، نبود venv متعارف خطا است. بدون این پرچم صرفاً وضعیت گزارش می‌شود.
- `--json`: خروجی قابل پردازش ماشینی؛ در حالت عادی متن خوانا چاپ می‌شود.
- Exit code: صفر در صورت برقراری الزامات، یک برای عدم انطباق نسخه یا venv، دو برای آرگومان نامعتبر (argparse).
- نبود pip، Ruff، ipykernel، Git، uv یا code فقط هشدار است؛ هیچ‌کدام لازمه اجرای پروژه نیستند.

## معماری

```mermaid
flowchart TD
    A[CLI arguments] --> B[Parse and validate]
    B --> C[Read selected environment facts]
    C --> D[Evaluate requirements]
    D --> E{Required checks pass?}
    E -->|Yes| F[Exit 0]
    E -->|No| G[Exit 1]
    D --> H[Text or JSON report]
    B -->|Invalid arguments| I[Exit 2]
```

الگوریتم: نسخه واقعی را از sys.version_info، مسیر را از sys.executable، پوشه کاری را از pathlib، و وضعیت venv را با مقایسه prefixها بخوان. metadata توزیع‌های اختیاری را بررسی کن؛ با shutil.which وجود فرمان‌ها را در PATH بسنج. نسخه major/minor را مقایسه کن. اگر venv اجباری و برقرار نیست خطا اضافه کن. ابزارهای اختیاری مفقود را در warnings قرار بده. گزارش را تولید و کد خروج مناسب را بازگردان.

تفکیک مسئولیت‌ها: `snapshot` ورودی سیستم را می‌خواند؛ `evaluate` تابع خالص و مستقل از ماشین است؛ `format_report` نمایش را جدا می‌کند؛ `main` آرگومان و خروجی را مدیریت می‌کند. این تفکیک اجازه می‌دهد تست بدون نصب نسخه‌های متعدد یا دستکاری سیستم انجام شود.

## اجرا از پوشه جلسه

```bash
python mini-project/environment_doctor.py --require-venv
python mini-project/environment_doctor.py --json
```

اگر عمداً از Python 3.13 استفاده می‌کنید:

```bash
python mini-project/environment_doctor.py --expected 3.13
```

نمونه خروجی فرضی در venv سالم:

```text
Status: PASS
Python: 3.14.2 (expected 3.14.x)
Implementation: cpython
Executable: /demo/.venv/bin/python
Working directory: /demo
Platform: Linux / x86_64
Inside venv: True
WARN: Optional package not installed: ruff
```

PATH یافت‌شده توسط shutil.which الزاماً همان aliasهای Shell نیست؛ وجود metadata بسته نیز سلامت import یا سازگاری آن را تضمین نمی‌کند. تشخیص venv برای venv متعارف است، نه همه انواع محیط‌ها (مثل Conda). گزارش فقط نسخه و چند وضعیت را می‌سنجد و تضمین امنیت یا آمادگی تولید نیست. مسیرهای فایل ممکن است نام کاربری داشته باشند؛ قبل از اشتراک‌گذاری بازبینی یا حذف کنید.

## تست‌ها

```bash
python -m unittest discover -s mini-project -p "test_*.py" -v
```

تست‌ها با داده‌های مصنوعی نسخه/پلتفرم کار می‌کنند و یک subprocess واقعی نیز دارند. آزمون‌ها تطابق نسخه، تفاوت major/minor، بی‌اهمیت بودن patch، محیط اجباری/اختیاری، هشدار ابزارهای مفقود، JSON، پیام متنی و کد خروج را می‌پوشانند. Mock برای جلوگیری از وابستگی تست به دستگاه است؛ در جلسه ۵۰ دقیق‌تر آموزش داده می‌شود.

| نسخه واقعی | انتظار | venv | اجباری؟ | خروجی |
| --- | --- | --- | --- | --- |
| 3.14.9 | 3.14 | بله | بله | PASS |
| 3.13.5 | 3.14 | بله | بله | FAIL |
| 3.14.1 | 3.14 | خیر | خیر | PASS |
| 3.14.1 | 3.14 | خیر | بله | FAIL |

## معیار پذیرش و تمرین توسعه

تمام تست‌ها باید موفق شوند؛ ابزار نباید تغییر خارجی ایجاد کند؛ مسیر اشتباه باید قابل تشخیص باشد؛ گزارش JSON باید قابل parse باشد. برای توسعه، بررسی نسخه patch یا وجود فایل تنظیمات را به صورت گزینه اختیاری اضافه کنید و حداقل سه تست جدید بنویسید. مقایسه نسخه را رشته‌ای انجام ندهید، چون `3.9` و `3.14` با مقایسه واژگانی ترتیب عددی ندارند.
