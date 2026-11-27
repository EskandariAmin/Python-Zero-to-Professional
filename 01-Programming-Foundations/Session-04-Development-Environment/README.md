# جلسه ۰۴ — نصب و آماده‌سازی حرفه‌ای محیط توسعه پایتون

**Python Development Environment and Professional Tooling**

[خانه دوره](../../README.md) · [ماژول اول](../README.md) · [جلسه قبل](../Session-03-Algorithmic-Thinking/README.md) · [سیلابس](../../SYLLABUS.md)

> نسخه هدف: Python 3.14.x (CPython). زمان کلاس: ۳ ساعت؛ مطالعه و آزمایش مستقل پیشنهادی: ۶ تا ۱۰ ساعت. برای شروع، فقط کاربری پایه کامپیوتر لازم است. مباحث نحوی پیشرفته در جلسات بعد باز می‌شوند. دستورات نصب را برای سیستم‌عامل خود انتخاب کنید، نه هر سه سیستم‌عامل.

## ۱. اهداف و مسیر مطالعه

پس از این جلسه باید بتوانید یک Python مشخص را نصب و شناسایی کنید، محیط مجزای پروژه را بسازید، وابستگی را در همان محیط نصب کنید، کد را در VS Code و Terminal و Notebook اجرا کنید، خطا را با Debugger پیدا کنید، کیفیت کد را با Ruff بررسی کنید و تغییرات را با Git ثبت کنید. مهم‌تر از حفظ دستورها این است که بتوانید توضیح دهید **کدام مفسر، از کدام پوشه، با کدام وابستگی و تنظیمات، کد را اجرا می‌کند**.

مسیر عملی: نصب مفسر → ترمینال → ساخت venv → اجرای مثال‌ها → انتخاب Interpreter → pip → Jupyter → Debugger → Ruff → Git → مسیر جایگزین uv → پروژه تشخیص محیط. اگر نصب ابزارهای اختیاری به علت اینترنت یا محدودیت سازمانی ممکن نبود، مثال‌های استاندارد و پروژه بدون آن‌ها اجرا می‌شوند.

```mermaid
flowchart TD
    A[Install Python 3.14] --> B[Verify version and executable]
    B --> C[Create virtual environment]
    C --> D[Run scripts and tests]
    C --> E[Select VS Code interpreter]
    E --> F[Debug and format]
    C --> G[Install ipykernel]
    G --> H[Select notebook kernel]
    D --> I[Git commit]
    F --> I
    H --> I
```

### پیش از شروع: ایمنی و قرارداد دستورها

- دستورهای هر بلوک را در Shell نوشته‌شده بالای آن اجرا کنید. علامت `>>>` مربوط به REPL است؛ آن را تایپ نکنید. `$` و `PS>` اگر در نمونه خروجی دیده شدند prompt هستند نه بخشی از دستور.
- از منابع رسمی دانلود کنید. به اسکریپت ناشناس، افزونه ناشناس یا بسته‌ای با نام مشابه بسته معتبر اعتماد نکنید. برای نصب کتابخانه در محیط پروژه به دسترسی مدیر سیستم نیاز ندارید.
- فرمان‌های Git این جزوه برای مخزن فعلی دوره هم قابل استفاده‌اند، ولی آزمایش `git init` را فقط در یک پوشه آزمایشی بیرون مخزن انجام دهید.
- در همه فرمان‌های بعد از فعال‌سازی، `python` به مفسر محیط پروژه اشاره می‌کند؛ اگر مطمئن نیستید ابتدا `python -c "import sys; print(sys.executable)"` را اجرا کنید.

## ۲. محیط توسعه از چه اجزایی تشکیل می‌شود؟

کد منبع یک فایل متنی است. مفسر (Interpreter) برنامه‌ای است که کد را اجرا می‌کند. ویرایشگر (Editor) متن را برای انسان قابل ویرایش می‌کند؛ IDE علاوه بر ویرایش، ابزارهای ساخت، آزمون، دیباگ و تحلیل کد را یکپارچه می‌کند. VS Code ویرایشگری توسعه‌پذیر است و با افزونه‌های مناسب نقش محیط توسعه را ایفا می‌کند. نصب افزونه Python به معنی نصب خود مفسر نیست.

| جزء | وظیفه | نمونه |
| --- | --- | --- |
| Interpreter | اجرای زبان | CPython 3.14 |
| Editor / IDE | نوشتن، مرور و تحلیل کد | VS Code، PyCharm |
| Terminal | رابط متنی برای تعامل با Shell | Windows Terminal، Terminal.app |
| Shell | تفسیر فرمان و راه‌اندازی فرایند | PowerShell، Bash، zsh، CMD |
| Package installer | نصب Distributionها | pip |
| Project manager | حل وابستگی و مدیریت محیط پروژه | uv |
| Kernel | فرایند اجرای سلول‌های Notebook | IPython kernel |
| Debugger | توقف و بررسی اجرای برنامه | debugpy، pdb |
| Linter / Formatter | کشف ایراد و یکدست‌سازی سبک | Ruff |
| Version control | ثبت تاریخچه فایل‌ها | Git |

```mermaid
flowchart LR
    U[Developer] --> V[VS Code]
    U --> T[Terminal]
    T --> S[Shell]
    V --> P[Selected Python]
    S --> P
    P --> L[Standard library]
    P --> M[Environment packages]
    V --> K[Jupyter kernel]
    K --> N[Kernel Python may differ]
```

### مثال ذهنی

اگر VS Code روی Python 3.14 و ترمینال روی 3.12 باشد، نصب یک پکیج در ترمینال الزاماً خطای import در ویرایشگر را حل نمی‌کند. ابتدا مسیر واقعی مفسر را مقایسه کنید. این سناریو بخش بزرگی از خطاهای شروع برنامه‌نویسی را توضیح می‌دهد.

## ۳. نصب Python در Windows

برای نسخه‌های جدید Windows از [صفحه رسمی دانلود Windows](https://www.python.org/downloads/windows/) و راهنمای [Python Install Manager](https://docs.python.org/3.14/using/windows.html) استفاده کنید. نصب‌کننده و معماری مناسب (x64 یا ARM64) را انتخاب کنید. Install Manager مسیر پیشنهادی جدید است؛ Launcher قدیمی `py.exe` ممکن است از قبل روی دستگاه وجود داشته باشد و نباید با فرمان‌های مدیریتی جدید اشتباه گرفته شود.

### ۳.۱. مسیر پیشنهادی: Python Install Manager

Install Manager را از python.org یا Microsoft Store نصب کنید. ترمینال جدید PowerShell باز کنید:

```powershell
py install 3.14
py list
py -3.14 --version
py -3.14 -c "import sys; print(sys.executable)"
```

اگر `py install` با Launcher قدیمی تداخل دارد، فرمان `pymanager install 3.14` را در صورت نصب Manager امتحان کنید یا مستندات رسمی رفع تداخل را دنبال کنید. اگر نصب‌کننده سنتی 3.14 در صفحه رسمی در دسترس است، گزینه افزودن Python به PATH را در صورت مناسب بودن فعال کنید؛ سپس مسیر مفسر را بررسی کنید. روی سیستم سازمانی به سیاست نصب نرم‌افزار احترام بگذارید.

```powershell
Get-Command python -All
Get-Command py -All
where.exe python
```

`where.exe` را صریح بنویسید چون `where` در PowerShell می‌تواند alias باشد. اگر اجرای `python` فروشگاه را باز می‌کند، App execution aliases و نصب واقعی را بررسی کنید. مسیر ناشناخته را کورکورانه به PATH اضافه نکنید. بستن و بازکردن Terminal یا VS Code پس از نصب معمولاً لازم است چون فرایند قبلی محیط قدیمی را به ارث برده است.

### ۳.۲. CMD در برابر PowerShell

```cmd
py -3.14 --version
where python
echo %PATH%
```

```powershell
py -3.14 --version
$env:Path -split ';'
```

PATH در Windows با `;` جدا می‌شود. سینتکس متغیرهای محیطی در CMD و PowerShell یکسان نیست. دستور `which` معمولاً برای Bash/zsh است نه CMD.

## ۴. نصب Python در Linux

در بسیاری از توزیع‌ها Python از قبل برای ابزارهای سیستم‌عامل نصب است. **Python سیستم را حذف، جایگزین یا با sudo pip تغییر ندهید.** توزیع‌های مختلف نسخه‌های متفاوتی دارند.

```bash
python3 --version
command -v python3
cat /etc/os-release
```

### ۴.۱. Ubuntu / Debian

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip git
python3 --version
```

این فرمان نسخه پیش‌فرض توزیع را می‌آورد، نه لزوماً 3.14. اگر مخزن رسمی توزیع بسته‌های `python3.14` و `python3.14-venv` را ارائه می‌کند، می‌توانید آن‌ها را نصب کنید. پیش از نصب با `apt-cache policy python3.14 python3.14-venv` وجود بسته را بررسی کنید. اگر نبود، به جای دستکاری Python سیستم از uv استفاده کنید (بخش ۱۰).

### ۴.۲. Fedora

```bash
sudo dnf install python3 python3-pip git
python3 --version
```

اگر نسخه توزیع با 3.14 متفاوت است مسیر uv را انتخاب کنید. روی Linuxهای دیگر از Package Manager رسمی همان توزیع استفاده کنید. ساخت Python از Source به ابزارهای build و کتابخانه‌های توسعه نیاز دارد و مسیر اصلی مبتدیان نیست؛ نصب مدیریت‌شده ساده‌تر است.

### ۴.۳. WSL

WSL یک محیط Linux روی Windows است. اگر داخل WSL کار می‌کنید، Python، venv، Git و پکیج‌ها را در همان Linux نصب کنید و VS Code را با افزونه WSL در همان محیط باز کنید. محیط مجازی Windows و WSL قابل اشتراک مستقیم نیست. برای کارایی و permission مناسب، پروژه Linux را ترجیحاً در فایل‌سیستم Linux نگه دارید.

## ۵. نصب Python در macOS

دو مسیر مستقل دارید: نصب بسته رسمی macOS از python.org (پیشنهاد آموزشی) یا استفاده از Homebrew در صورت نصب قبلی آن. بسته رسمی مناسب نسخه macOS و معماری دستگاه را انتخاب کنید.

```bash
uname -m
python3.14 --version
command -v python3.14
```

اگر Homebrew از قبل نصب است، می‌توانید این مسیر جایگزین را انتخاب کنید:

```bash
brew install python@3.14
python3.14 --version
```

اگر فرمان پیدا نشد، `brew --prefix python@3.14` و راهنمای `brew info python@3.14` را بررسی کنید؛ مسیر را با توجه به معماری دستگاه تنظیم کنید. روی Apple Silicon معمولاً Homebrew در `/opt/homebrew` و روی Intel اغلب در `/usr/local` نصب می‌شود؛ این مسیرها قطعی نیستند. Python متعلق به سیستم یا ابزارهای Apple را تغییر ندهید. در نصب رسمی، اگر خطای گواهی TLS رخ داد، راهنمای نصب و اسکریپت گواهی همراه همان نصب را بررسی کنید؛ اعتبارسنجی TLS را خاموش نکنید.

### ۵.۱. معیار پایان نصب برای هر سیستم‌عامل

خروجی `--version` باید خانواده 3.14 را نشان دهد. patch version (بخش سوم) ممکن است متفاوت باشد. فرمان زیر باید مسیر واقعی مفسر را چاپ کند؛ در Windows پیش از venv از `py -3.14` و در Linux/macOS از `python3.14` استفاده کنید.

```bash
python3.14 -c "import sys, platform; print(sys.version); print(sys.executable); print(platform.machine())"
```

نسخه زبان با معماری ماشین فرق دارد. x86_64 و arm64 معماری‌اند، 3.14 نسخه Python است. مثال‌های این جلسه به جز آزمایش‌های مختص ابزار، با 3.13 نیز قابل اجرا هستند؛ هدف دوره 3.14 باقی می‌ماند.

## ۶. Terminal، Shell و مسیرها

Shell یک فرایند است که فرمان را تجزیه می‌کند، نقل‌قول و متغیرهای محیطی را تفسیر می‌کند، برنامه را پیدا می‌کند و آن را اجرا می‌کند. پوشه کاری فعلی (Current Working Directory یا CWD) تعیین می‌کند مسیرهای نسبی از کجا شروع شوند. مسیر مطلق از ریشه سیستم‌فایل آغاز می‌شود؛ مسیر نسبی از CWD.

| فعالیت | PowerShell | CMD | Bash/zsh |
| --- | --- | --- | --- |
| پوشه فعلی | `Get-Location` | `cd` | `pwd` |
| فهرست | `Get-ChildItem` | `dir` | `ls -la` |
| تغییر پوشه | `Set-Location "My Folder"` | `cd /d "My Folder"` | `cd "My Folder"` |
| ایجاد پوشه | `New-Item -ItemType Directory demo` | `mkdir demo` | `mkdir demo` |
| مسیر فرمان | `Get-Command python -All` | `where python` | `command -v python` |
| وضعیت خروج آخر | `$LASTEXITCODE` | `%ERRORLEVEL%` (با echo) | `$?` (با echo) |
| خواندن فایل | `Get-Content file.txt` | `type file.txt` | `cat file.txt` |

در CMD، `/d` برای تغییر Drive به همراه پوشه کاربرد دارد. در PowerShell و Bash، نام فایل دارای فاصله را داخل نقل‌قول بگذارید. برای نمایش خروجی به فایل در هر سه shell از `>` استفاده می‌شود، اما توجه کنید فایل موجود را بازنویسی می‌کند و Encoding پیش‌فرض می‌تواند متفاوت باشد.

### ۶.۱. PATH چگونه کار می‌کند؟

PATH فهرست پوشه‌هایی است که Shell (و در بعضی موقعیت‌ها سیستم‌عامل) برای پیدا کردن فایل اجرایی جست‌وجو می‌کند. Shell ممکن است قبل از آن alias، تابع یا فرمان داخلی خود را بررسی کند. وجود `python.exe` روی دیسک الزاماً به معنی پیدا شدن آن با نام `python` نیست.

```mermaid
flowchart TD
    A[Type python] --> B{Alias or shell function?}
    B -->|Yes| C[Resolve shell mapping]
    B -->|No| D[Search executable paths]
    D --> E{Found?}
    E -->|Yes| F[Start selected interpreter]
    E -->|No| G[Command not found]
    C --> F
```

مثال تغییر موقت PATH فقط برای ترمینال فعلی، با مسیر فرضی واقعی که خودتان باید جایگزین کنید:

```powershell
$env:Path = "C:\Tools\Python314;" + $env:Path
```

```bash
export PATH="$HOME/tools/python314/bin:$PATH"
```

تغییر دائمی در Windows از Environment Variables در Settings و در Bash/zsh با فایل پیکربندی مناسب همان shell ممکن است. تغییر موقت را ابتدا آزمایش کنید. PATH با `PYTHONPATH` متفاوت است: اولی برای یافتن برنامه اجرایی، دومی می‌تواند مسیر جست‌وجوی import را تغییر دهد. در پروژه‌های معمول نیازی به تنظیم عمومی `PYTHONPATH` نداریم؛ ممکن است باعث import اشتباه در پروژه‌های دیگر شود.

### ۶.۲. متغیر محیطی (Environment Variable)

متغیر محیطی اطلاعاتی است که فرایند از محیط والد به ارث می‌برد. برای تنظیمات ساده، بدون تغییر کد مفید است. مثال قابل اجرا در PowerShell:

```powershell
$env:COURSE_MODE = "development"
python -c "import os; print(os.getenv('COURSE_MODE', 'default'))"
Remove-Item Env:COURSE_MODE
```

در Bash/zsh:

```bash
export COURSE_MODE=development
python -c "import os; print(os.getenv('COURSE_MODE', 'default'))"
unset COURSE_MODE
```

فایل `.env` به‌خودی‌خود توسط Python خوانده نمی‌شود؛ ابزار یا برنامه باید آن را بارگذاری کند. متغیر محیطی نیز گاوصندوق نیست: ممکن است در فرایند فرزند، گزارش‌ها یا ابزار دیباگ دیده شود. رمزها را در Git، Notebook یا خروجی پروژه ثبت نکنید.

## ۷. نخستین برنامه: Script، REPL و Module

از ریشه مخزن وارد پوشه جلسه شوید:

```bash
cd 01-Programming-Foundations/Session-04-Development-Environment
```

Python در حالت REPL (Read–Evaluate–Print Loop) کد را می‌خواند، اجرا می‌کند و نتیجه expression را نمایش می‌دهد. برای ورود، `python` و برای خروج `exit()` را اجرا کنید (پیش از venv از فرمان نسخه‌دار سیستم خود استفاده کنید).

```pycon
>>> 2 + 3
5
>>> name = "Python"
>>> print(name)
Python
>>> exit()
```

در فایل `.py`، یک expression بدون print معمولاً چیزی در خروجی استاندارد نمایش نمی‌دهد. REPL حالت موقتی دارد؛ با خروج، متغیرها از بین می‌روند. اسکریپت را ذخیره می‌کنیم تا دوباره اجرا شود.

```python
print("Hello, Python!")
```

```bash
python examples/01_hello.py
python -m this
python -c "print(2 + 3)"
```

`-m` ماژول را با سازوکار import اجرا می‌کند؛ `-c` کد کوتاه را از خط فرمان می‌گیرد. `python -m pip` یعنی pip متعلق به همین مفسر را اجرا کن. `python script.py` فایل را اجرا می‌کند. اجرای ماژول و فایل می‌تواند رفتار متفاوتی در مسیر import و package context داشته باشد؛ جلسه ۳۷ آن را کامل می‌کند.

```mermaid
flowchart LR
    A[Source file or REPL] --> B[Python process]
    B --> C[Import resolution]
    C --> D[Execute statements]
    D --> E[stdout and stderr]
    D --> F[Exit code]
```

## ۸. محیط مجازی با venv

دو پروژه ممکن است نسخه‌های متفاوت یک کتابخانه را لازم داشته باشند. نصب همه پکیج‌ها در یک محیط عمومی می‌تواند تعارض ایجاد کند. venv مسیر نصب وابستگی و prefix را برای پروژه جدا می‌کند؛ سیستم‌عامل، شبکه و فایل‌ها را ایزوله امنیتی نمی‌کند و Docker یا VM نیست.

```mermaid
flowchart TD
    P[Base Python 3.14] --> A[Project A .venv]
    P --> B[Project B .venv]
    A --> A1[Package version 1]
    B --> B1[Package version 2]
```

### ۸.۱. ایجاد و فعال‌سازی — فقط یکی را انتخاب کنید

در Windows PowerShell:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
python -m pip --version
```

در Windows CMD:

```cmd
py -3.14 -m venv .venv
.venv\Scripts\activate.bat
python --version
```

در Linux و macOS با Bash/zsh:

```bash
python3.14 -m venv .venv
source .venv/bin/activate
python --version
python -m pip --version
```

اگر PowerShell اجرای Activate.ps1 را به علت سیاست امنیتی منع کرد، هیچ نیازی به تضعیف سیاست سیستم نیست. بدون activation مستقیماً مفسر را اجرا کنید:

```powershell
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m pip --version
```

و در Bash/zsh:

```bash
.venv/bin/python --version
.venv/bin/python -m pip --version
```

فعال‌سازی صرفاً PATH و برخی متغیرهای shell را برای راحتی تغییر می‌دهد. برای خروج از محیط فعال، `deactivate` را اجرا کنید. وجود `(.venv)` در prompt اثبات قطعی نیست؛ مسیر مفسر و prefix را چک کنید:

```bash
python -c "import sys; print(sys.executable); print(sys.prefix); print(sys.base_prefix); print(sys.prefix != sys.base_prefix)"
```

در venv معمولی، مقایسه دو prefix باید True شود. `VIRTUAL_ENV` ممکن است هنگام استفاده مستقیم از مفسر محیط تنظیم نشده باشد. بعضی محیط‌های دیگر مانند Conda لزوماً با این مقایسه شناسایی نمی‌شوند. ساختار متعارف:

```text
.venv/
  pyvenv.cfg
  Scripts/            # Windows
  Lib/site-packages/  # Windows
  bin/                # Linux / macOS (instead of Scripts)
  lib/python3.14/site-packages/
```

### ۸.۲. بازتولید محیط

venv را به Git اضافه نکنید و بین کامپیوترها کپی نکنید؛ مسیرهای مطلق و وابستگی به نصب پایه ممکن است آن را خراب کنند. در پوشه‌ای تازه یک venv دیگر بسازید و وابستگی‌ها را از فایل پروژه نصب کنید. قبل از حذف محیط، مطمئن شوید کدهای منبع درون آن نیستند. با دستور `python -m venv .venv-test` می‌توانید یک محیط آزمایشی مستقل داشته باشید.

## ۹. pip، PyPI و مدیریت وابستگی‌ها

PyPI فهرست توزیع‌های پایتون است. pip ابزار نصب آن‌هاست. Package در معنای import با نام Distribution در PyPI الزاماً یکسان نیست. برای نمونه توزیع `beautifulsoup4` با `bs4` import می‌شود. Standard Library مانند `json` نیاز به نصب pip ندارد. Module یک واحد قابل import و Package نوعی ماژول با قابلیت داشتن زیرماژول است؛ توضیح دقیق در جلسه ۳۷.

### ۹.۱. نصب، بررسی، حذف

در venv فعال (این بخش نیازمند اینترنت است):

```bash
python -m pip --version
python -m pip install --upgrade pip
python -m pip install requests
python -m pip show requests
python -m pip list
python -m pip check
python -c "import requests; print(requests.__version__)"
```

`pip check` ناسازگاری وابستگی‌های اعلام‌شده را پیدا می‌کند، نه تمام ایرادهای امنیتی یا اجرایی. `pip list` فهرست نصب‌شده را نشان می‌دهد. حذف بسته با `python -m pip uninstall requests` انجام می‌شود و وابستگی‌های باقی‌مانده خودکار الزاماً حذف نمی‌شوند.

### ۹.۲. نسخه‌ها و حل وابستگی

```text
requests>=2.32,<3
```

این محدودیت می‌گوید نسخه حداقل 2.32 و کمتر از 3.0 باشد؛ آخرین نسخه را تضمین نمی‌کند. `==` نسخه دقیق، `>=` کف و `<` سقف است. برای اجرای فرمان با محدودیت در shell نقل‌قول ضروری است:

```bash
python -m pip install "requests>=2.32,<3"
```

اگر A به B نسخه کمتر از 2 نیاز دارد و C به B نسخه 2 یا بیشتر، resolver ممکن است نتواند نسخه مشترک پیدا کند. نسخه سازگار A یا C را بررسی کنید؛ استفاده از `--no-deps` راه‌حل عمومی نیست.

```mermaid
flowchart TD
    A[Project] --> B[Package A]
    A --> C[Package C]
    B --> D[B version below 2]
    C --> E[B version 2 or higher]
    D --> F[No common version]
    E --> F
```

### ۹.۳. requirements و pyproject

`requirements.txt` ورودی نصب pip است. `pyproject.toml` می‌تواند متادیتا، نیازمندی نسخه Python، وابستگی‌های مستقیم و تنظیمات ابزارها را نگه دارد. Lockfile نتیجه حل وابستگی را ثبت می‌کند؛ هدفش بازتولید دقیق‌تر است. `pip freeze` تصویر بسته‌های نصب‌شده در محیط فعلی است (ممکن است شامل بسته‌های غیرضروری یا محدود به پلتفرم باشد) و معادل کامل lockfile چندسکویی نیست.

```bash
python -m pip freeze > requirements-snapshot.txt
python -m pip install -r requirements-snapshot.txt
```

در Windows PowerShell قدیمی، Encoding خروجی `>` ممکن است UTF-16 باشد؛ برای فایل requirements در Windows PowerShell 5.1 از دستور زیر استفاده کنید یا Encoding را بررسی کنید:

```powershell
python -m pip freeze | Set-Content -Encoding ascii requirements-snapshot.txt
```

این نمونه برای فهرست ساده ASCII است؛ برای مسیرهای غیر ASCII از UTF-8 بدون BOM (مثلاً PowerShell 7 با `utf8NoBOM`) استفاده کنید. بازتولید علاوه بر نسخه پکیج به نسخه Python، سیستم‌عامل، معماری، بسته‌های باینری و تنظیمات وابسته است.

### ۹.۴. خطاهای رایج نصب و امنیت

خطای `externally-managed-environment` در برخی توزیع‌ها به این معنی است که محیط تحت مدیریت سیستم‌عامل است (PEP 668). venv بسازید؛ به سراغ `sudo pip` یا دور زدن محدودیت نروید. `No matching distribution found` می‌تواند ناشی از نسخه Python، معماری، محدودیت نسخه یا شاخص پکیج باشد. در `SSLError` تاریخ سیستم، پراکسی و CA سازمانی را بررسی کنید؛ TLS را غیرفعال نکنید. Wheel فایل توزیع ساخته‌شده است، sdist کد منبع بسته‌بندی‌شده و گاهی نیازمند ساخت محلی. دانلود بسته کد ناشناخته می‌تواند خطر داشته باشد؛ منبع، نام و نسخه را بررسی کنید.

## ۱۰. uv — مسیر جایگزین مدیریت پروژه

uv ابزار مدیریت Python، محیط و وابستگی است. این مسیر را **به‌عنوان جایگزین** venv/pip برای پروژه آزمایشی جداگانه اجرا کنید؛ محیط دستی فعلی را با `uv sync` بدون آگاهی تغییر ندهید، زیرا sync می‌تواند پکیج‌های اضافی را حذف کند.

### ۱۰.۱. نصب uv

راهنمای [رسمی نصب](https://docs.astral.sh/uv/getting-started/installation/) مسیرهای متنوعی دارد. در Windows اگر winget در دسترس است:

```powershell
winget install --id astral-sh.uv -e
```

در macOS با Homebrew نصب‌شده:

```bash
brew install uv
```

در Linux/macOS می‌توان از Installer رسمی استفاده کرد. روش قابل بازبینی به جای pipe مستقیم به shell:

```bash
curl -fLsS https://astral.sh/uv/install.sh -o uv-install.sh
# Review uv-install.sh before executing it.
sh uv-install.sh
```

از نصب‌کننده رسمی یا نسخه مناسب Releaseها استفاده کنید؛ اگر شبکه سازمانی محدود است طبق سیاست سازمان عمل کنید. در ترمینال تازه `uv --version` را بررسی کنید. نسخه نصب‌شده به زمان نصب وابسته است.

### ۱۰.۲. مدیریت نسخه Python و پروژه

در یک پوشه آزمایشی خارج از مخزن دوره:

```bash
uv python install 3.14
uv python list --only-installed
uv init --python 3.14 uv-demo
cd uv-demo
uv python pin 3.14
uv add requests
uv add --dev ruff
uv run python --version
uv run python main.py
uv run ruff check .
uv lock
uv sync --locked
```

`uv init` اسکلت پروژه می‌سازد؛ `uv add` وابستگی را در pyproject ثبت و lock/sync می‌کند. `uv add --dev` گروه توسعه را تغییر می‌دهد. `uv run` محیط پروژه را آماده و فرمان را اجرا می‌کند و در حالت عادی ممکن است lockfile را به‌روز کند. `uv sync --locked` اگر lockfile با تعریف پروژه هماهنگ نباشد خطا می‌دهد؛ lock را بی‌صدا تغییر نمی‌دهد. `.python-version` انتخاب نسخه را هدایت می‌کند، `requires-python` دامنه سازگاری اعلام‌شده است. برای تمرین reproducibility، پس از commit کردن `pyproject.toml`، `uv.lock` و `.python-version` در یک clone تازه `uv sync --locked` اجرا کنید.

```mermaid
flowchart LR
    A[pyproject.toml] --> B[Resolver]
    C[Python version and platform] --> B
    B --> D[uv.lock]
    D --> E[uv sync --locked]
    E --> F[.venv]
    F --> G[uv run command]
```

### ۱۰.۳. uv در Linux برای نسخه 3.14 بدون تغییر سیستم

اگر توزیع 3.14 ارائه نمی‌دهد، پس از نصب uv به پوشه جلسه برگردید و فقط اگر `.venv` موجود نیست، دستور زیر را اجرا کنید:

```bash
uv python install 3.14
uv venv --python 3.14 --seed .venv
source .venv/bin/activate
python --version
```

`--seed` ابزارهای اولیه نصب (از جمله pip) را اضافه می‌کند. uv venv بدون seed لزوماً pip ندارد؛ برای آن می‌توان از `uv pip` استفاده کرد. `uv pip install` رابطی شبیه pip است و به‌تنهایی وابستگی پروژه را در pyproject ثبت نمی‌کند؛ برای پروژه uv از `uv add` استفاده کنید.

## ۱۱. VS Code — نصب و تنظیم حرفه‌ای

از [صفحه رسمی VS Code](https://code.visualstudio.com/download) نسخه مناسب سیستم‌عامل را نصب کنید. در macOS برای فعال‌کردن `code` از Command Palette فرمان `Shell Command: Install 'code' command in PATH` را اجرا کنید. در Windows/Linux بسته نصب ممکن است آن را اضافه کند. اگر دستور `code .` کار نکرد، از File → Open Folder استفاده کنید.

پوشه جلسه چهارم را به عنوان Workspace باز کنید، نه یک فایل منفرد؛ تنظیمات `.vscode` داخل همین پوشه برای آزمایش‌ها آماده شده‌اند و تنظیمات کل مخزن را تغییر نمی‌دهند. افزونه‌ها را از Marketplace با شناسه و ناشر معتبر نصب کنید:

| افزونه | شناسه |
| --- | --- |
| Python (Microsoft) | `ms-python.python` |
| Pylance (Microsoft) | `ms-python.vscode-pylance` |
| Python Debugger (Microsoft) | `ms-python.debugpy` |
| Jupyter (Microsoft) | `ms-toolsai.jupyter` |
| Ruff (Astral) | `charliermarsh.ruff` |

می‌توانید از بخش Extensions یا CLI استفاده کنید:

```bash
code --install-extension ms-python.python
code --install-extension ms-python.vscode-pylance
code --install-extension ms-python.debugpy
code --install-extension ms-toolsai.jupyter
code --install-extension charliermarsh.ruff
code .
```

Workspace Trust را فقط برای کدی فعال کنید که می‌شناسید و بررسی کرده‌اید. سپس Ctrl+Shift+P (در macOS: Cmd+Shift+P) → `Python: Select Interpreter` → مفسر `.venv` همین جلسه. اگر دیده نشد از Enter interpreter path استفاده کنید. Terminal تازه بسازید و مسیر `sys.executable` را مقایسه کنید. تنظیم `python.defaultInterpreterPath` یک پیش‌فرض اولیه است، نه الزام به تغییر انتخاب قبلی workspace.

### ۱۱.۱. اجرای کد و تفاوت مسیرها

فایل `examples/01_hello.py` را باز کنید و Run Python File را انتخاب کنید. برای جلوگیری از ابهام، مسیر Terminal، مسیر مفسر و CWD را بررسی کنید. افزونه Code Runner الزامی نیست و ممکن است Python دیگری انتخاب کند. فایل تنظیمات پیشنهادی در [settings.json](.vscode/settings.json) است؛ formatter برای Python محدود شده تا روی زبان‌های دیگر اثر نگذارد.

```mermaid
flowchart TD
    A[Open folder] --> B[Select interpreter]
    B --> C[New terminal]
    C --> D[Check sys.executable]
    B --> E[Run Python file]
    E --> F[Compare runtime path]
    D --> F
    F --> G{Same environment?}
    G -->|Yes| H[Continue]
    G -->|No| B
```

## ۱۲. Jupyter، IPython و Notebook

Notebook یک سند شامل سلول کد، متن Markdown، متادیتا و احتمالاً خروجی است. فایل `.ipynb` خودِ فرایند اجرا نیست. Kernel فرایندی است که کد را اجرا می‌کند و حالت متغیرها را نگه می‌دارد. JupyterLab رابط کاربری مرورگری و IPython محیط تعاملی پیشرفته پایتون است. در VS Code افزونه Jupyter به kernel متصل می‌شود؛ نصب `ipykernel` در venv برای اجرای محلی سلول‌های Python کافی است و JupyterLab فقط برای رابط مستقل لازم است.

```bash
python -m pip install ipykernel
```

فایل [environment-lab.ipynb](notebooks/environment-lab.ipynb) را باز کنید؛ از بالای Notebook گزینه Select Kernel را بزنید و Python Environments → `.venv` همین جلسه را انتخاب کنید. سلول اول مسیر مفسر را چاپ می‌کند. اگر محیط ظاهر نشد از انتخاب مجدد یا ثبت kernelspec با نام یکتا استفاده کنید:

```bash
python -m ipykernel install --user --name python-course-314 --display-name "Python Course (3.14)"
```

این ثبت به مسیر محیط فعلی وابسته است. پس از حذف یا جابه‌جایی venv ممکن است kernelspec قدیمی شود. برای مشاهده `jupyter kernelspec list` و برای حذف ثبت آزمایشی `jupyter kernelspec uninstall python-course-314` را اجرا کنید؛ این دستور مفسر را حذف نمی‌کند.

برای رابط مرورگری اختیاری:

```bash
python -m pip install jupyterlab
jupyter lab
```

سرور را محلی نگه دارید، URL حاوی token را منتشر نکنید و برای خروج از سرور Ctrl+C را در Terminal بزنید. اگر در Notebook نیاز به نصب بسته داشتید `%pip install ...` از IPython به محیط kernel مربوط است؛ بهتر است وابستگی‌ها در فایل پروژه ثبت شوند و نصب در Terminal انجام شود.

```mermaid
flowchart LR
    N[Notebook document] --> UI[VS Code or JupyterLab]
    UI --> K[Kernel process]
    K --> P[Python interpreter]
    P --> M[Environment packages]
    K --> O[Cell output]
```

### ۱۲.۱. ترتیب سلول‌ها و Hidden State

اگر سلول اول `x = 10`، سلول دوم `x += 5` و سلول سوم `print(x)` باشد، اجرای دوباره سلول دوم خروجی را از 15 به 20 تغییر می‌دهد. شماره اجرای سلول تاریخچه اجراست، نه شماره موقعیت آن در فایل. پیش از تحویل Notebook، Restart Kernel و Run All را انجام دهید و خروجی را بررسی کنید. Notebook ناشناس را بدون بررسی اجرا نکنید. کدهای مهم را نهایتاً به `.py` قابل تست منتقل کنید.

## ۱۳. Debugger — از خطا تا علت ریشه‌ای

Debugger اجرای برنامه را در نقطه توقف (Breakpoint) متوقف می‌کند تا متغیرها، Call Stack و مسیر اجرا قابل مشاهده باشند. خطای نحوی قبل از اجرا کشف می‌شود، خطای زمان اجرا هنگام اجرای دستور، و خطای منطقی ممکن است بدون exception خروجی اشتباه بسازد.

مثال در [10_debug_target.py](examples/10_debug_target.py) مجموع سبد را محاسبه می‌کند. یک breakpoint روی `total += price * quantity` بگذارید. از Run and Debug تنظیم `Session 04: debug invoice` را انتخاب و F5 را بزنید. فایل [launch.json](.vscode/launch.json) مفسر منتخب workspace و CWD پوشه جلسه را استفاده می‌کند.

| عملیات | کلید متداول | مفهوم |
| --- | --- | --- |
| Continue | F5 | ادامه تا breakpoint بعدی |
| Step Over | F10 | اجرای خط جاری بدون ورود به تابع |
| Step Into | F11 | ورود به تابع فراخوانی‌شده |
| Step Out | Shift+F11 | خروج از تابع فعلی |
| Stop | Shift+F5 | پایان اجرای دیباگ |

در macOS/لپ‌تاپ ممکن است Fn یا تنظیم کلیدها لازم باشد. پنل Variables مقادیر محلی و عمومی را نشان می‌دهد، Watch عبارت‌های انتخابی را ارزیابی می‌کند و Call Stack زنجیره فراخوانی‌ها را نمایش می‌دهد. Debug Console محیط ارزیابی است، نه Shell. عبارت Watch ممکن است اثر جانبی داشته باشد؛ از تغییر داده واقعی در دیباگ خودداری کنید.

### ۱۳.۱. Trace Table آزمایش

سبد شامل `(120, 2)` و `(50, 3)` است. پیش از اجرای خط انباره، جدول زیر را پیش‌بینی کنید:

| گام | price | quantity | total قبل | total بعد |
| --- | ---: | ---: | ---: | ---: |
| ۱ | 120 | 2 | 0 | 240 |
| ۲ | 50 | 3 | 240 | 390 |

اگر `total = price * quantity` به جای `+=` نوشته شود، خروجی 150 خواهد بود. Debugger می‌تواند نشان دهد دقیقاً کدام گام مقدار قبلی را از دست داده است. برای تمرین، فایل را موقتاً تغییر دهید و سپس با Git diff یا Undo برگردانید.

### ۱۳.۲. pdb بدون VS Code

```bash
python -m pdb examples/10_debug_target.py
```

در prompt `(Pdb)` از `l` (list)، `n` (next)، `s` (step)، `p total` (در محدوده مناسب)، `where` و `q` استفاده کنید. `breakpoint()` نیز می‌تواند توقف تعاملی ایجاد کند؛ آن را در کد نهایی رها نکنید. دیباگر ابزار مشاهده است و جای تست خودکار را نمی‌گیرد.

## ۱۴. Ruff، سبک کد و کنترل کیفیت

Formatter قالب ظاهری را یکدست می‌کند. Linter الگوهای مشکوک و نقض بعضی قواعد را گزارش می‌کند. Type checker ناسازگاری نوع‌های اعلامی را تحلیل می‌کند. Test رفتار برنامه را می‌سنجد. این ابزارها مکمل‌اند؛ هیچ‌یک به تنهایی صحت معنایی را تضمین نمی‌کند.

```bash
python -m pip install ruff
python -m ruff check .
python -m ruff format --check .
```

اگر بررسی قالب فایل‌ها نیاز به اصلاح نشان داد، ابتدا diff را بررسی کنید و سپس `python -m ruff format .` را در پوشه جلسه اجرا کنید. اجرای Ruff روی بسته در محیط تولید تأیید نشده است.

نصب افزونه Ruff در VS Code لزوماً CLI قابل استفاده در Terminal را نصب نمی‌کند. تنظیمات محلی در [pyproject.toml](pyproject.toml) است. `target-version = "py314"` هدف قواعد زبانی است، نه نصب مفسر. برای نمایش یک خطای واقعی، فایل عمداً معیوب [ruff-before.txt](examples/ruff-before.txt) را در پوشه جلسه با نام `ruff_demo.py` کپی کنید:

```powershell
Copy-Item examples/ruff-before.txt ruff_demo.py
```

```bash
cp examples/ruff-before.txt ruff_demo.py
```

سپس (خطا در دو فرمان اول مورد انتظار است):

```bash
python -m ruff check ruff_demo.py
python -m ruff format --check ruff_demo.py
python -m ruff check --fix ruff_demo.py
python -m ruff format ruff_demo.py
python -m ruff check ruff_demo.py
python -m ruff format --check ruff_demo.py
python ruff_demo.py
```

کد F401 یعنی import بلااستفاده. `--fix` اصلاح خودکار مجاز را اعمال می‌کند؛ همیشه diff را بازبینی کنید و تست‌ها را دوباره اجرا کنید. اصلاحات unsafe را کورکورانه فعال نکنید. بعد از آزمایش فایل موقت `ruff_demo.py` را حذف کنید (فقط همان فایل). PEP 8 راهنمای سبک است و Ruff همه جنبه‌های آن را الزاماً بررسی نمی‌کند. قواعد آموزش حرفه‌ای در جلسه ۵۱ تکمیل می‌شوند.

## ۱۵. Git و GitHub در جریان کار روزانه

Git سیستم کنترل نسخه توزیع‌شده است؛ GitHub سرویس میزبانی و همکاری است. Git محلی بدون اینترنت کار می‌کند. سه ناحیه اصلی: Working Tree (فایل‌های قابل ویرایش)، Index یا Staging Area (تصویر تغییرات انتخاب‌شده)، و Repository History (commitها).

```mermaid
flowchart LR
    A[Working tree] -->|git add| B[Staging area]
    B -->|git commit| C[Local history]
    C -->|git push| D[Remote repository]
    D -->|git fetch| E[Remote tracking refs]
    E -->|merge or rebase| C
```

### ۱۵.۱. نصب و بررسی

Windows: [Git for Windows](https://git-scm.com/install/windows)؛ Linux: Package Manager توزیع (`sudo apt install git` یا `sudo dnf install git`)؛ macOS: `xcode-select --install` در صورت نیاز یا `brew install git`. سپس:

```bash
 git --version
 git config --global user.name "Your Name"
 git config --global user.email "YOUR_EMAIL"
```

نام و ایمیل متادیتای commit هستند، نه احراز هویت GitHub. ایمیل مناسب حریم خصوصی را انتخاب کنید (GitHub noreply در صورت نیاز). `--global` بر تنظیمات کاربر اثر می‌گذارد؛ برای هویت خاص پروژه می‌توان در مخزن از `git config user.name ...` بدون global استفاده کرد.

### ۱۵.۲. تمرین آزمایشی خارج از مخزن دوره

در پوشه خالی خارج از دوره:

```bash
 git init -b main
 git status
```

با ویرایشگر فایل `hello.py` را بسازید و `print("Hello")` بنویسید. سپس:

```bash
 git add hello.py
 git diff --cached
 git commit -m "Add hello script"
 git log --oneline
```

فایل را تغییر دهید. `git diff` تغییرات unstaged را نشان می‌دهد، `git diff --cached` تغییرات staged را. برای خارج کردن فایل از staging بدون حذف تغییرات کاری `git restore --staged hello.py` را بعد از وجود اولین commit اجرا کنید. `git restore hello.py` تغییرات unstaged را از بین می‌برد؛ قبل از اجرای آن diff را ببینید. از force push و reset سخت در این تمرین استفاده نکنید.

### ۱۵.۳. مخزن موجود دوره

در ریشه مخزن دوره از `git status` و `git remote -v` استفاده کنید. اگر `origin` موجود است دوباره add نکنید. `git push` پس از تنظیم upstream کافی است. برای خطای non-fast-forward ابتدا `git fetch` و `git status` و تاریخچه را بررسی کنید؛ تغییرات محلی و remote را آگاهانه ادغام کنید. GitHub برای HTTPS از token یا Credential Manager استفاده می‌کند، نه گذرواژه عادی حساب. رمز یا token را در URL مخزن یا کد ثبت نکنید.

`.gitignore` فایل‌های untracked را از افزودن عادی مستثنی می‌کند، نه فایل‌های قبلاً tracked را. نمونه‌های ضروری: `.venv/`، `__pycache__/`، `.env`، `.ipynb_checkpoints/`، `.ruff_cache/`. اگر راز منتشر شد، حذف آن از فایل کافی نیست؛ اعتبار آن را لغو/تعویض کنید و تاریخچه را طبق رویه امنیتی پاکسازی کنید.

## ۱۶. ساختار پروژه استاندارد و قابلیت بازتولید

برای شروع، ساختار کوچک کافی است؛ برای پروژه واقعی ماژول‌های مستقل، تست و متادیتا را اضافه کنید. در این جلسه ساختار `src/` را فقط معرفی می‌کنیم؛ Packaging حرفه‌ای در جلسه ۴۹ تدریس می‌شود.

```text
sample-project/
  README.md
  pyproject.toml
  .gitignore
  .python-version   # when using uv
  uv.lock           # when using uv
  src/
    sample_app/
      __init__.py
      main.py
  tests/
  .venv/            # local only, do not commit
```

قابلیت بازتولید یعنی نفر دوم بتواند با همان کد، نسخه Python، وابستگی‌ها و تنظیمات، رفتار مورد انتظار را بازسازی کند. commit کد بدون فایل وابستگی یا دستور اجرا کافی نیست. از ثبت مسیر مطلق شخصی در launch.json خودداری کنید. تنظیمات workspace این جلسه فقط در پوشه جلسه هستند؛ پروژه‌های بعدی ممکن است تنظیم مستقل داشته باشند.

## ۱۷. راهنمای عیب‌یابی سیستماتیک

اصل مهم: ابتدا شواهد جمع کنید، سپس یک تغییر کوچک اعمال کنید، بعد مجدداً آزمایش کنید. نصب دوباره همه ابزارها بدون تشخیص علت، معمولاً زمان را تلف می‌کند.

```mermaid
flowchart TD
    A[Python command fails] --> B{Version command works?}
    B -->|No| C[Check install and PATH]
    B -->|Yes| D[Check sys.executable and CWD]
    D --> E{Import fails?}
    E -->|Yes| F[Check pip and package name]
    E -->|No| G[Read traceback and debug]
    F --> H[Select correct environment]
    C --> I[Retest one change]
    H --> I
    G --> I
```

| علامت | بررسی | راه‌حل محتمل |
| --- | --- | --- |
| python not found | `Get-Command` یا `command -v` | نصب یا اصلاح PATH / ترمینال تازه |
| نسخه اشتباه | `sys.executable` و `--version` | انتخاب مفسر نسخه‌دار و ساخت venv صحیح |
| ModuleNotFoundError | `python -m pip show NAME` | نصب در همان محیط، بررسی نام import |
| ImportError از فایل محلی | مسیر `module.__file__` | تغییر نام فایل‌هایی مثل `json.py` یا `requests.py` |
| can't open file | CWD و وجود فایل | رفتن به پوشه صحیح یا مسیر مطلق |
| خطای فعال‌سازی PowerShell | اجرای مستقیم مفسر venv | بدون تغییر سیاست امنیتی |
| pip externally managed | بررسی prefix | venv مجزا |
| kernel متفاوت | `sys.executable` در سلول | انتخاب Kernel و Restart |
| breakpoint بی‌اثر | انتخاب launch config و فایل | اجرای Debug به جای Run |
| ruff not found | `python -m ruff --version` | نصب CLI در venv |
| خروجی متفاوت Notebook | ترتیب اجرا و state | Restart and Run All |
| Git origin already exists | `git remote -v` | در صورت نیاز `git remote set-url origin URL` |

در خطای traceback معمولاً آخرین خط نوع و پیام exception را دارد؛ فریم‌های بالاتر مسیر رسیدن به خطا را نشان می‌دهند. نمونه: FileNotFoundError ممکن است از CWD نادرست باشد نه نبود فایل در کل دیسک. کد [05_working_directory.py](examples/05_working_directory.py) این تفاوت را نشان می‌دهد.

## ۱۸. مثال‌های اجرایی، تمرین و پروژه

[راهنمای مثال‌ها](examples/README.md) شامل کد و خروجی ثبت‌شده است. [Notebook](notebooks/environment-lab.ipynb) را پس از نصب ipykernel اجرا کنید. [۲۰ تمرین](exercises/README.md) و [پاسخ‌های تشریحی](solutions/README.md) مستقل‌اند. [پروژه Environment Doctor](mini-project/README.md) ابزار تشخیص محیط با کتابخانه استاندارد، خروجی JSON اختیاری و تست خودکار است. این ابزار چیزی نصب یا حذف نمی‌کند؛ به جای نمایش همه متغیرهای محیطی، فقط وضعیت لازم را بررسی می‌کند. گزارش مسیرها ممکن است نام کاربری داشته باشد؛ پیش از انتشار آن را بازبینی کنید.

```bash
python mini-project/environment_doctor.py --require-venv
python -m unittest discover -s mini-project -p "test_*.py" -v
```

از پوشه جلسه اجرا کنید. ابزار نسخه هدف 3.14 را به‌طور پیش‌فرض بررسی می‌کند؛ اگر عمداً در 3.13 آزمایش می‌کنید `--expected 3.13` را به فرمان اضافه کنید. اجرای تست پروژه به نصب Ruff، Jupyter یا uv نیاز ندارد.

## ۱۹. چک‌لیست پایان جلسه (Definition of Done)

- [ ] نسخه و معماری Python را می‌دانم و مسیر اجرایی آن را یافته‌ام.
- [ ] مفهوم Shell، CWD، PATH و متغیر محیطی را توضیح می‌دهم.
- [ ] یک venv ساخته‌ام و با prefix و executable آن را تأیید کرده‌ام.
- [ ] مثال‌ها را از Terminal و VS Code اجرا کرده‌ام و تفاوت interpreter را بررسی کرده‌ام.
- [ ] یک بسته آزمایشی در venv نصب کرده و `pip check` را اجرا کرده‌ام.
- [ ] یک Notebook را با Kernel صحیح از ابتدا اجرا کرده‌ام.
- [ ] یک breakpoint و Trace Table را بررسی کرده‌ام.
- [ ] یک نمونه خطادار را با Ruff اصلاح و تست کرده‌ام.
- [ ] وضعیت Git و تغییرات staged را بررسی کرده‌ام و راز یا venv را commit نکرده‌ام.
- [ ] پروژه Environment Doctor و تست‌ها را اجرا کرده‌ام.
- [ ] در صورت دسترسی، مسیر جایگزین uv را در پروژه جداگانه تمرین کرده‌ام.

[Cheat Sheet](cheat-sheet.md) · [مصاحبه](interview-questions.md) · [واژه‌نامه](glossary.md) · [منابع رسمی](references.md)

جلسه بعد: ساختار و اجرای برنامه؛ Syntax، Indentation، Statements، Expressions، AST و Bytecode. در آن جلسه به زبان Python به‌طور رسمی وارد می‌شویم.
