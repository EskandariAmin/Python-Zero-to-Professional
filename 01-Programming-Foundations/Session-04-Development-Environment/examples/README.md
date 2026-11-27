# مثال‌های اجرایی جلسه چهارم

[جزوه اصلی](../README.md)

از پوشه جلسه و با مفسر محیط مجازی اجرا کنید. خروجی‌های زیر در محیط محلی Python 3.13.5 ثبت شده‌اند؛ مسیرها و نسخه‌ها نمونه‌اند و روی دستگاه شما تغییر می‌کنند. مثال‌ها از کتابخانه استاندارد استفاده می‌کنند.

## 01. اولین اجرای اسکریپت

[01_hello.py](01_hello.py)

```bash
python examples/01_hello.py
```

```python
print("Hello, Python!")
```

خروجی نمونه (مسیرهای محلی در صورت نیاز جایگزین شده‌اند):

```text
Hello, Python!
```

**تحلیل:** تابع print یک رشته را به stdout می‌فرستد؛ از Terminal و Run Python File نتیجه را مقایسه کنید.

**فعالیت:** رشته را به نام خود تغییر دهید.

## 02. نسخه و مسیر مفسر

[02_interpreter.py](02_interpreter.py)

```bash
python examples/02_interpreter.py
```

```python
import sys

print("Version:", sys.version.split()[0])
print("Executable:", sys.executable)
print("Implementation:", sys.implementation.name)
```

خروجی نمونه (مسیرهای محلی در صورت نیاز جایگزین شده‌اند):

```text
Version: 3.13.5
Executable: <PYTHON_PREFIX>/bin/python
Implementation: cpython
```

**تحلیل:** sys.version نسخه، sys.executable مسیر فرایند و sys.implementation پیاده‌سازی را نشان می‌دهد. مسیر به دستگاه وابسته است.

**فعالیت:** همین کد را با دو مفسر اجرا کنید.

## 03. شناسایی venv

[03_prefixes.py](03_prefixes.py)

```bash
python examples/03_prefixes.py
```

```python
import sys

print("Prefix:", sys.prefix)
print("Base prefix:", sys.base_prefix)
print("Inside venv:", sys.prefix != sys.base_prefix)
```

خروجی نمونه (مسیرهای محلی در صورت نیاز جایگزین شده‌اند):

```text
Prefix: <PYTHON_PREFIX>
Base prefix: /usr
Inside venv: True
```

**تحلیل:** در venv متعارف prefix پروژه از prefix نصب پایه متفاوت است؛ activation ضروری نیست.

**فعالیت:** با اجرای مستقیم .venv و مفسر پایه مقایسه کنید.

## 04. خواندن تنظیمات از محیط

[04_environment.py](04_environment.py)

```bash
python examples/04_environment.py
```

```python
import os

mode = os.getenv("COURSE_MODE", "default")
print("Mode:", mode)
```

خروجی نمونه (مسیرهای محلی در صورت نیاز جایگزین شده‌اند):

```text
Mode: default
```

**تحلیل:** getenv مقدار متغیر یا پیش‌فرض را می‌دهد؛ همه متغیرها را چاپ نکنید تا اسرار افشا نشوند.

**فعالیت:** COURSE_MODE را در Shell تغییر دهید و دوباره اجرا کنید.

## 05. مسیر فایل و پوشه کاری

[05_working_directory.py](05_working_directory.py)

```bash
python examples/05_working_directory.py
```

```python
from pathlib import Path

print("CWD:", Path.cwd())
print("Script directory:", Path(__file__).resolve().parent)
print("Script exists:", Path(__file__).is_file())
```

خروجی نمونه (مسیرهای محلی در صورت نیاز جایگزین شده‌اند):

```text
CWD: <SESSION>
Script directory: <SESSION>/examples
Script exists: True
```

**تحلیل:** CWD از Shell به ارث می‌رسد و الزاماً پوشه فایل نیست. __file__ به فایل اسکریپت اشاره می‌کند.

**فعالیت:** از ریشه مخزن و پوشه جلسه اجرا کنید.

## 06. جست‌وجوی فرمان

[06_command_lookup.py](06_command_lookup.py)

```bash
python examples/06_command_lookup.py
```

```python
import shutil

for name in ("python", "python3", "git", "uv"):
    print(name, "->", shutil.which(name))
```

خروجی نمونه (مسیرهای محلی در صورت نیاز جایگزین شده‌اند):

```text
python -> <PYTHON_PREFIX>/bin/python
python3 -> <PYTHON_PREFIX>/bin/python3
git -> /usr/bin/git
uv -> <PYTHON_PREFIX>/bin/uv
```

**تحلیل:** shutil.which جست‌وجوی اجرایی را با PATH انجام می‌دهد؛ alias و functionهای Shell را لزوماً نمی‌بیند. None یعنی در جست‌وجوی خود پیدا نکرده است.

**فعالیت:** نتیجه را با Get-Command یا command -v مقایسه کنید.

## 07. مسیر import و تشخیص سایه‌اندازی

[07_module_location.py](07_module_location.py)

```bash
python examples/07_module_location.py
```

```python
import json
import sys

print("json module:", json.__file__)
print("First import path:", sys.path[0])
print(json.dumps({"course": "Python"}))
```

خروجی نمونه (مسیرهای محلی در صورت نیاز جایگزین شده‌اند):

```text
json module: /usr/lib/python3.13/json/__init__.py
First import path: <SESSION>/examples
{"course": "Python"}
```

**تحلیل:** json از کتابخانه استاندارد است؛ مسیر آن کمک می‌کند فایل محلی هم‌نام را تشخیص دهیم. sys.path با PATH یکی نیست.

**فعالیت:** در پوشه آزمایشی جدا فایل هم‌نام json.py را بررسی کنید و سپس تغییر نام دهید.

## 08. مشاهده توزیع نصب‌شده

[08_package_metadata.py](08_package_metadata.py)

```bash
python examples/08_package_metadata.py
```

```python
from importlib.metadata import PackageNotFoundError, version

for name in ("pip", "ruff", "ipykernel"):
    try:
        print(name, version(name))
    except PackageNotFoundError:
        print(name, "not installed")
```

خروجی نمونه (مسیرهای محلی در صورت نیاز جایگزین شده‌اند):

```text
pip 25.1.1
ruff not installed
ipykernel 7.2.0
```

**تحلیل:** version اطلاعات Distribution را بدون import خود بسته می‌خواند؛ نبود ابزار اختیاری نباید باعث crash شود.

**فعالیت:** قبل و بعد از نصب Ruff در venv اجرا کنید.

## 09. آرگومان خط فرمان

[09_arguments.py](09_arguments.py)

```bash
python examples/09_arguments.py
```

```python
import sys

print("Script:", sys.argv[0])
print("Arguments:", sys.argv[1:])
```

خروجی نمونه (مسیرهای محلی در صورت نیاز جایگزین شده‌اند):

```text
Script: examples/09_arguments.py
Arguments: []
```

**تحلیل:** sys.argv[0] معمولاً نام اسکریپت است؛ باقی عناصر رشته‌های ورودی‌اند.

**فعالیت:** با python examples/09_arguments.py "Hello world" 42 اجرا کنید.

## 10. هدف دیباگ و انباره

[10_debug_target.py](10_debug_target.py)

```bash
python examples/10_debug_target.py
```

```python
def invoice_total(items):
    total = 0
    for price, quantity in items:
        total += price * quantity
    return total


cart = [(120, 2), (50, 3)]
print("Total:", invoice_total(cart))
```

خروجی نمونه (مسیرهای محلی در صورت نیاز جایگزین شده‌اند):

```text
Total: 390
```

**تحلیل:** تابع دو ردیف را جمع می‌کند؛ در breakpoint روی += مقدار قبلی total را ببینید.

**فعالیت:** Step Into و Step Out را تمرین و Trace Table را تکمیل کنید.

## 11. کد خروج فرایند

[11_exit_code.py](11_exit_code.py)

```bash
python examples/11_exit_code.py
```

```python
import sys

if len(sys.argv) > 1 and sys.argv[1] == "fail":
    print("Demo failure", file=sys.stderr)
    sys.exit(2)

print("Success")
```

خروجی نمونه (مسیرهای محلی در صورت نیاز جایگزین شده‌اند):

```text
Success
```

**تحلیل:** کد خروج صفر موفقیت متعارف است؛ مقدار غیرصفر خطا یا وضعیت خاص را گزارش می‌کند. stderr برای پیام خطا جداست.

**فعالیت:** با آرگومان fail اجرا و exit code را در Shell بررسی کنید.

## 12. اجرای مفسر درست در فرایند فرزند

[12_subprocess.py](12_subprocess.py)

```bash
python examples/12_subprocess.py
```

```python
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "-c", "print(6 * 7)"],
    capture_output=True,
    text=True,
    check=True,
)
print("Child output:", result.stdout.strip())
print("Exit code:", result.returncode)
```

خروجی نمونه (مسیرهای محلی در صورت نیاز جایگزین شده‌اند):

```text
Child output: 42
Exit code: 0
```

**تحلیل:** sys.executable همان مفسر جاری را مشخص می‌کند؛ آرگومان‌ها لیست هستند و نیازی به shell=True نیست.

**فعالیت:** عددها را تغییر دهید؛ خطای فرزند را عمداً در آزمایش کنترل‌شده بررسی کنید.

## 13. فایل موقت و Encoding

[13_safe_tempfile.py](13_safe_tempfile.py)

```bash
python examples/13_safe_tempfile.py
```

```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as directory:
    path = Path(directory) / "message.txt"
    path.write_text("سلام", encoding="utf-8")
    print("Text:", path.read_text(encoding="utf-8"))
    print("Bytes:", len(path.read_bytes()))
print("Temporary directory cleaned")
```

خروجی نمونه (مسیرهای محلی در صورت نیاز جایگزین شده‌اند):

```text
Text: سلام
Bytes: 8
Temporary directory cleaned
```

**تحلیل:** با TemporaryDirectory فایل خارج از مخزن ساخته و پاک می‌شود؛ UTF-8 صریح از تفاوت پیش‌فرض پلتفرم جلوگیری می‌کند.

**فعالیت:** رشته ترکیبی فارسی و Emoji را امتحان کنید.

## 14. آزمون ساده و محدودیت assert

[14_assertions.py](14_assertions.py)

```bash
python examples/14_assertions.py
```

```python
def double(number):
    return number * 2


assert double(3) == 6
assert double(0) == 0
assert double(-2) == -4
print("Three assertions passed")
```

خروجی نمونه (مسیرهای محلی در صورت نیاز جایگزین شده‌اند):

```text
Three assertions passed
```

**تحلیل:** assert برای بررسی فرض توسعه مناسب است ولی با python -O ممکن است حذف شود؛ برای اعتبارسنجی ورودی از شرط و exception استفاده کنید.

**فعالیت:** یک پاسخ نادرست را موقتاً وارد کنید و traceback را بخوانید.

## 15. خواندن استثنا

[15_traceback.py](15_traceback.py)

```bash
python examples/15_traceback.py
```

```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as directory:
    try:
        (Path(directory) / "missing.txt").read_text(encoding="utf-8")
    except FileNotFoundError as error:
        print(type(error).__name__)
        print("The requested file does not exist.")
```

خروجی نمونه (مسیرهای محلی در صورت نیاز جایگزین شده‌اند):

```text
FileNotFoundError
The requested file does not exist.
```

**تحلیل:** فایل در پوشه موقت تازه وجود ندارد؛ except خطای مشخص را می‌گیرد و به جای مسیر خصوصی پیام کوتاه می‌دهد.

**فعالیت:** در محیط آزمایشی فایل را بسازید و رفتار را مقایسه کنید.

## 16. شناخت پلتفرم

[16_platform.py](16_platform.py)

```bash
python examples/16_platform.py
```

```python
import os
import platform
import struct

print("OS:", platform.system())
print("Machine:", platform.machine())
print("Pointer bits:", struct.calcsize("P") * 8)
print("PATH separator:", repr(os.pathsep))
```

خروجی نمونه (مسیرهای محلی در صورت نیاز جایگزین شده‌اند):

```text
OS: Linux
Machine: x86_64
Pointer bits: 64
PATH separator: ':'
```

**تحلیل:** platform اطلاعات عمومی سیستم و struct اندازه اشاره‌گر مفسر را نشان می‌دهند؛ معماری CPU و bitness فرایند یکی نیستند.

**فعالیت:** جداکننده PATH را روی سیستم‌عامل دیگری مقایسه کنید.
