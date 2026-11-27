# پاسخ تشریحی تمرین‌های جلسه چهارم

[جزوه اصلی](../README.md) · [صورت تمرین‌ها](../exercises/README.md)

دستورهای سیستم‌عامل خود را انتخاب کنید. تمرین نصب اختیاری به اینترنت نیاز دارد. ابتدا پاسخ را بدون مراجعه به راه‌حل بنویسید؛ مسیرهای خصوصی را منتشر نکنید.

## مقدماتی

### 01. نقش ابزارها

**مسئله:** تفاوت Interpreter، Shell، Terminal، VS Code و Kernel را با یک سناریوی اجرای کد توضیح دهید. نصب افزونه Python چه چیزی را تضمین نمی‌کند؟

**حل:** Terminal رابط تعامل است؛ Shell فرمان را تفسیر و فرایند را شروع می‌کند. Interpreter کد Python را اجرا می‌کند. VS Code ویرایش و ابزارهای توسعه را یکپارچه می‌کند. Kernel فرایند اجرای سلول Notebook است. افزونه Python خود مفسر نیست؛ مسیر واقعی را با sys.executable بررسی کنید.

### 02. تأیید نصب

**مسئله:** با توجه به سیستم‌عامل خود، Python 3.14 را شناسایی کنید و نسخه، مسیر و پیاده‌سازی را گزارش کنید. مسیر شخصی را قبل از انتشار حذف کنید.

**حل:** در Windows از py -3.14 و در Linux/macOS از python3.14 (یا مسیر نسخه مدیریت‌شده) استفاده کنید. پس از فعال‌سازی venv فرمان زیر مشترک است. اگر 3.13 دیدید، نصب 3.14 یا انتخاب Interpreter را بررسی کنید.

```bash
python --version
python -c "import sys; print(sys.executable); print(sys.implementation.name)"
```

### 03. مسیر نسبی

**مسئله:** پوشه کاری `/course` و فایل `/course/session/examples/hello.py` است. مسیر نسبی فایل چیست؟ آیا اجرای فایل CWD را خودکار به پوشه فایل تغییر می‌دهد؟

**حل:** مسیر نسبی `session/examples/hello.py` است. CWD معمولاً از فرایند والد به ارث می‌رسد و با اجرای اسکریپت خودکار عوض نمی‌شود. با pathlib می‌توانید پوشه فایل را مستقل از CWD پیدا کنید.

```python
from pathlib import PurePosixPath

file = PurePosixPath("/course/session/examples/hello.py")
print(file.relative_to("/course"))
print(file.parent)
```
خروجی: `session/examples/hello.py` و `/course/session/examples`.

### 04. REPL و Script

**مسئله:** نتیجه اجرای `2 + 3` در REPL و در فایل .py چیست؟ یک دستور برای نمایش نتیجه در هر دو حالت بنویسید.

**حل:** REPL مقدار expression را به‌صورت تعاملی نشان می‌دهد. در اسکریپت معمولی expression تنها به stdout چیزی نمی‌فرستد. print در هر دو 5 را چاپ می‌کند.

```python
print(2 + 3)
```

### 05. ساخت محیط

**مسئله:** یک venv به نام .venv-test با Python 3.14 بسازید و بدون activation اجرا کنید. سپس تفاوت prefixها را توضیح دهید.

**حل:** Windows PowerShell: `py -3.14 -m venv .venv-test` و `.\.venv-test\Scripts\python.exe -c "import sys; print(sys.prefix != sys.base_prefix)"`. Linux/macOS: `python3.14 -m venv .venv-test` و `.venv-test/bin/python -c "import sys; print(sys.prefix != sys.base_prefix)"`. خروجی True برای venv معمولی است. فعال‌سازی فقط تسهیل دسترسی در Shell است.

## متوسط

### 06. متغیر محیطی

**مسئله:** برنامه‌ای بنویسید که COURSE_MODE را بخواند و اگر وجود نداشت مقدار training را نمایش دهد. در هر دو Shell نمونه نحوه تنظیم را بنویسید.

**حل:** getenv پیش‌فرض را فقط هنگام نبود کلید برمی‌گرداند؛ رشته خالی یک مقدار موجود است.

```python
import os

print(os.getenv("COURSE_MODE", "training"))
```
PowerShell: `$env:COURSE_MODE = "practice"` و بعد `Remove-Item Env:COURSE_MODE`؛ Bash: `export COURSE_MODE=practice` و بعد `unset COURSE_MODE`. فقط محیط فرایند فعلی و فرزندان بعدی تغییر می‌کند.

### 07. PATH و ترتیب جست‌وجو

**مسئله:** در Bash دو پوشه `/opt/p312/bin` و `/opt/p314/bin` به این ترتیب در PATH هستند و هر دو python دارند. در نبود alias و cache، کدام انتخاب می‌شود؟ چگونه بدون تغییر دائمی 3.14 را اجرا می‌کنید؟

**حل:** در فرض سؤال، اولی انتخاب می‌شود. `/opt/p314/bin/python --version` مسیر صریح است. همچنین `export PATH="/opt/p314/bin:$PATH"` ترتیب را در shell فعلی تغییر می‌دهد. با `command -v python` تأیید کنید؛ مسیرهای سؤال فرضی‌اند.

### 08. pip متعلق به کدام Python؟

**مسئله:** یک کاربر pip install requests انجام می‌دهد ولی برنامه ModuleNotFoundError دارد. سه بررسی قابل اجرا و یک راه‌حل بنویسید.

**حل:** مفسر و pip را مقایسه کنید؛ بسته را در همان venv نصب کنید.

```bash
python -c "import sys; print(sys.executable)"
python -m pip --version
python -m pip show requests
python -m pip install requests
python -c "import requests; print(requests.__file__)"
```
پیش از نصب، محیط پروژه را تأیید کنید. اگر هنوز خطا هست نام import، سایه‌اندازی فایل و traceback را بررسی کنید.

### 09. نسخه وابستگی

**مسئله:** آیا نسخه‌های 2.31، 2.32، 2.40 و 3.0 با requests>=2.32,<3 سازگارند؟ تفاوت freeze و lock را شرح دهید.

**حل:** 2.32 و 2.40 در بازه‌اند؛ 2.31 پایین‌تر و 3.0 خارج از سقف است (با فرض نسخه‌های نهایی معمولی). freeze فهرست نصب فعلی است؛ lock نتیجه حل وابستگی پروژه را ثبت می‌کند و می‌تواند اطلاعات دقیق‌تر و شاخه‌های پلتفرمی داشته باشد. سازگاری عملی نسخه فقط با این شرط تضمین نمی‌شود.

### 10. Kernel اشتباه

**مسئله:** در ترمینال VS Code، Python 3.14 ولی در Notebook نسخه 3.13 گزارش می‌شود. چگونه بدون نصب دوباره برنامه مشکل را حل می‌کنید؟

**حل:** در Notebook `import sys; print(sys.executable)` را اجرا کنید. در Select Kernel، محیط .venv همان پروژه را انتخاب کنید. در محیط درست ipykernel باید نصب باشد؛ در صورت نیاز `python -m pip install ipykernel` را در آن اجرا کنید. سپس Restart Kernel و Run All. Interpreter و Kernel مستقل‌اند.

## پیشرفته

### 11. Trace Table دیباگ

**مسئله:** برای سبد [(10, 3), (7, 2), (5, 4)] جدول انباره را بنویسید. breakpoint را کجا قرار می‌دهید و چه Watchهایی مفیدند؟

**حل:** | گام | price | quantity | total قبل | total بعد |
| --- | ---: | ---: | ---: | ---: |
| 1 | 10 | 3 | 0 | 30 |
| 2 | 7 | 2 | 30 | 44 |
| 3 | 5 | 4 | 44 | 64 |

روی خط `total += price * quantity` توقف کنید و price، quantity، total و price * quantity را ببینید. Step Over مقدار بعدی را نشان می‌دهد.

```python
total = 0
for price, quantity in [(10, 3), (7, 2), (5, 4)]:
    total += price * quantity
    print(total)
```
خروجی: 30، 44، 64.

### 12. بررسی وابستگی متعارض

**مسئله:** A به B>=1,<2 و C به B>=2,<3 وابسته است. آیا در یک محیط نسخه‌ای مشترک وجود دارد؟ دو راه‌حل اصولی ارائه دهید.

**حل:** اشتراک بازه‌ها تهی است. می‌توان نسخه سازگار A یا C را یافت (با بررسی changelog و تست) یا اگر برنامه‌ها مستقل‌اند، آن‌ها را در محیط‌های مجزا اجرا کرد. اگر هر دو در یک برنامه لازم‌اند، جداسازی ساده venv کافی نیست و شاید بازطراحی سرویس لازم باشد. --no-deps تعارض واقعی را حل نمی‌کند.

### 13. فرایند فرزند

**مسئله:** برنامه‌ای بنویسید که با همان مفسر فعلی یک محاسبه در subprocess اجرا کند و stdout و returncode را نشان دهد. چرا shell=True نیاز نیست؟

**حل:** آرگومان‌ها به شکل لیست به برنامه داده می‌شوند و از جست‌وجوی python متفاوت جلوگیری می‌شود.

```python
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "-c", "print(7 * 8)"],
    capture_output=True, text=True, check=True,
)
print(result.stdout.strip(), result.returncode)
```
خروجی `56 0`. check=True خطای غیرصفر را به exception تبدیل می‌کند. در این مثال کد ثابت و قابل اعتماد است.

### 14. بازتولید پروژه uv

**مسئله:** در پوشه آزمایشی پروژه uv بسازید، requests و Ruff را اضافه کنید و سه فایل مهم برای بازتولید را نام ببرید. از چه فرمانی برای جلوگیری از تغییر بی‌صدای lock استفاده می‌کنید؟

**حل:** در پوشه خارج از مخزن دوره: `uv init --python 3.14 practice-uv`، `cd practice-uv`، `uv python pin 3.14`، `uv add requests`، `uv add --dev ruff`، `uv lock` و `uv sync --locked`. فایل‌های pyproject.toml، uv.lock و .python-version همراه کد commit شوند؛ .venv خیر. sync --locked در صورت قدیمی بودن lock خطا می‌دهد. اجرای واقعی نیازمند uv و دسترسی به پکیج‌هاست.

### 15. کنترل کیفیت و Git

**مسئله:** در پوشه آزمایشی، نمونه Ruff را کپی و اصلاح کنید. سپس کد اصلاح‌شده را stage کنید. تفاوت formatter، linter و test را با یک مثال توضیح دهید.

**حل:** در پوشه آزمایشی جداگانه و پس از نصب Ruff، `python -m ruff check --fix ruff_demo.py` و `python -m ruff format ruff_demo.py`، سپس هر دو check بدون اصلاح را اجرا کنید. `git add ruff_demo.py` و `git diff --cached` در مخزن آزمایشی. Linter می‌تواند import بلااستفاده را گزارش کند؛ formatter فاصله را تنظیم می‌کند؛ test باید خروجی 5 را بررسی کند. قبل از commit خروجی و diff را بررسی کنید.

## اشکال‌زدایی

### 16. PowerShell و activation

**مسئله:** اجرای Activate.ps1 با خطای execution policy متوقف شده است. بدون کاهش امنیت چه دستوری برای نصب و اجرای یک پکیج می‌زنید؟

**حل:** مستقیماً از مفسر محیط استفاده کنید؛ نیازی به تغییر execution policy نیست.

```powershell
.\.venv\Scripts\python.exe -m pip install requests
.\.venv\Scripts\python.exe -c "import requests; print(requests.__version__)"
```
این دستور فرض می‌کند .venv از قبل ساخته شده است.

### 17. نام فایل json.py

**مسئله:** فایل json.py در پوشه اسکریپت ساخته‌اید و `import json` رفتار عجیب دارد. علت و روش بررسی را توضیح دهید.

**حل:** مسیر اسکریپت معمولاً در جست‌وجوی import اولویت دارد؛ فایل محلی می‌تواند کتابخانه استاندارد را shadow کند. از پوشه مسئله‌دار `python -c "import importlib.util; print(importlib.util.find_spec('json').origin)"` مسیر را بررسی کنید. فایل محلی را تغییر نام دهید، فرایند Python یا Kernel را از نو شروع کنید و دوباره مسیر را بررسی کنید. حذف گسترده فایل‌ها لازم نیست.

### 18. Gitignore و origin

**مسئله:** مخزن قبلاً origin دارد. venv نیز در git status به صورت tracked تغییر کرده است. چرا gitignore جدید مشکل tracked را حل نمی‌کند؟ راه‌حل امن پیشنهاد کنید.

**حل:** origin را با `git remote -v` بررسی کنید و تنها اگر اشتباه است `git remote set-url origin URL` بزنید. gitignore فایل‌های untracked را مستثنی می‌کند. اگر .venv قبلاً tracked شده و واقعاً باید خارج شود، ابتدا `git ls-files .venv` و diff را بررسی کنید؛ سپس `git rm -r --cached -- .venv` فایل‌ها را از index حذف می‌کند نه از دیسک، و تغییر staged باید بررسی و commit شود. اگر راز commit شده، لغو/تعویض اعتبار هم ضروری است.

## چالشی

### 19. تست تابع تشخیصی

**مسئله:** برای تابع evaluate در Environment Doctor سه آزمون طراحی کنید که patch متفاوت، نبود Ruff و نسخه نامعتبر را بررسی کنند. آیا هشدار باید کد خروج غیرصفر ایجاد کند؟

**حل:** patch در قرارداد نادیده گرفته می‌شود؛ نبود Ruff هشدار اختیاری است؛ mismatch نسخه خطا است. در پوشه mini-project می‌توانید کد زیر را اجرا کنید.

```python
from environment_doctor import evaluate

data = {"version": [3, 14, 99], "venv": True,
        "packages": {"ruff": None}, "commands": {}}
result = evaluate(data, require_venv=True)
assert result["ok"]
assert "Optional package not installed: ruff" in result["warnings"]
data["version"] = [3, 13, 5]
assert not evaluate(data)["ok"]
print("Checks passed")
```
هشدار اختیاری به تنهایی خطا نیست. آزمون‌های جامع فایل test_environment_doctor.py نیز سناریوها را جداگانه بررسی می‌کنند.

### 20. بازسازی روی ماشین دوم

**مسئله:** یک برنامه اجرایی برای تحویل پروژه به همکلاسی با سیستم‌عامل دیگر بنویسید: نسخه، dependency، Notebook، تست، Git و اطلاعات خصوصی. چه چیزی را نمی‌توان صرفاً از pass شدن تست نتیجه گرفت؟

**حل:** ۱. کد، README و تعریف وابستگی/lock را commit کنید؛ .venv، token، خروجی خصوصی Notebook و مسیرهای مطلق را حذف کنید. ۲. ماشین دوم clone و Python 3.14 مناسب معماری را نصب کند. ۳. venv تازه یا uv sync --locked را انجام دهد. ۴. interpreter و kernel را تأیید و Notebook را Restart and Run All کند. ۵. تست، Ruff و Environment Doctor را اجرا کند. ۶. خروجی و خطاها را مستند کند. Pass شدن تست فقط رفتار سنجیده‌شده را تأیید می‌کند، نه همه ورودی‌ها، امنیت، عملکرد یا تمام سیستم‌عامل‌ها.
