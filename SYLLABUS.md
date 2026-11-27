# سیلابس جامع ۶۰ جلسه‌ای Python

[بازگشت به صفحه اصلی](README.md)

> وضعیت: جلسات ۰۱ تا ۰۶ آماده مطالعه؛ جلسات ۰۷ تا ۶۰ برنامه‌ریزی‌شده؛ این فایل جایگزین جزوه جلسات نیست. زمان ۳ ساعت برای هر جلسه، مبنای برنامه‌ریزی آموزش و کار عملی است؛ تمرین مستقل و پروژه‌های نهایی زمان بیشتری نیاز دارند.

پیش‌نیاز شروع: کاربری پایه کامپیوتر. هر ماژول بر ماژول‌های قبل تکیه دارد. در جلسه ۱ تا ۳ مثال‌ها با اجرای اختیاری یا پیش‌بینی خروجی ارائه می‌شوند؛ نصب رسمی در جلسه ۴ است. Git و تست سبک از نخستین پروژه‌ها به‌صورت تدریجی معرفی می‌شوند و در ماژول ۹ به‌طور عمیق بررسی خواهند شد.

## ماژول 1 — مبانی علوم کامپیوتر و برنامه‌نویسی

**هدف:** درک مدل اجرای برنامه و تبدیل مسئله به الگوریتم؛ نوشتن نخستین برنامه‌ها.

[صفحه ماژول](01-Programming-Foundations/README.md)

| جلسه | عنوان | سرفصل‌ها | فعالیت عملی |
| --- | --- | --- | --- |
| 01 | [تاریخچه و فلسفه پایتون](01-Programming-Foundations/Session-01-Python-Introduction/README.md) | تاریخچه زبان‌ها، پیدایش Python، خانواده پیاده‌سازی‌ها، نسخه‌ها، Paradigm، Zen of Python، کاربردها و محدودیت‌ها | مقایسه سبک‌ها و تحلیل نمونه‌های ساده |
| 02 | [مبانی علوم کامپیوتر](01-Programming-Foundations/Session-02-Computer-Science-Basics/README.md) | CPU، RAM، Storage، سیستم‌عامل، بیت و بایت، مبناهای عددی، Unicode و Encoding | تبدیل مبنا و نمایش داده |
| 03 | [تفکر الگوریتمی](01-Programming-Foundations/Session-03-Algorithmic-Thinking/README.md) | Algorithm، Pseudocode، Flowchart، Computational Thinking، تجزیه مسئله و آزمون دستی | طراحی الگوریتم محاسبه نمره |
| 04 | [نصب و آماده‌سازی محیط](01-Programming-Foundations/Session-04-Development-Environment/README.md) | Python، VS Code، Terminal، PATH، REPL، Jupyter، venv، pip، uv، Debugger، Ruff، Git و انتخاب Interpreter | اجرای اسکریپت در محیط مجزا |
| 05 | [ساختار و اجرای برنامه](01-Programming-Foundations/Session-05-Python-Syntax/README.md) | Syntax، Semantics، Tokenization، Keywords، Literals، Indentation، Comments، Docstrings، Statements، Expressions، AST، Compiler، Bytecode، dis، pycache و خطاها | تحلیل ایستای کد و رفع SyntaxError |
| 06 | [متغیرها و مدل داده](01-Programming-Foundations/Session-06-Variables-and-Objects/README.md) | Assignment، Binding، Identity، Type، Value، Aliasing، Mutability، Unpacking، Copy، Scope، GC، Interning و Type Annotations | پروفایل دانشجو و Snapshot، ماشین‌حساب و مبدل واحد |

[آزمون جامع پایان ماژول اول](01-Programming-Foundations/Module-01-Assessment/README.md)

## ماژول 2 — مبانی زبان پایتون

**هدف:** نوشتن برنامه‌های تعاملی و کنترل جریان اجرا.

[صفحه ماژول](02-Python-Fundamentals/README.md)

| جلسه | عنوان | سرفصل‌ها | فعالیت عملی |
| --- | --- | --- | --- |
| 07 | انواع داده عددی | int، float، complex، bool، Decimal، Fraction، تبدیل نوع و دقت اعشاری | محاسبات عددی و مالی ساده |
| 08 | عملگرها | Arithmetic، Comparison، Logical، Assignment، Bitwise، Membership، Identity، Precedence و Short-circuit | ارزیابی عبارت‌های ترکیبی |
| 09 | رشته‌ها | Unicode، Indexing، Slicing، Escape Sequences، String Methods، immutability | پردازش و نرمال‌سازی متن |
| 10 | ورودی، خروجی و قالب‌بندی | print، input، f-string، format، Formatting Mini-Language | چاپ گزارش جدولی |
| 11 | ساختارهای تصمیم‌گیری | if، elif، else، Nested Conditions، Ternary، Truthiness، match-case | محاسبه وضعیت نمرات |
| 12 | حلقه‌ها و تکرار | for، while، range، break، continue، Loop Else، Nested Loops | بازی حدس عدد |

## ماژول 3 — ساختمان داده‌ها و الگوریتم‌ها

**هدف:** انتخاب ساختار داده مناسب و تحلیل هزینه الگوریتم‌های پایه.

[صفحه ماژول](03-Data-Structures/README.md)

| جلسه | عنوان | سرفصل‌ها | فعالیت عملی |
| --- | --- | --- | --- |
| 13 | لیست‌ها | List، CRUD، Indexing، Slicing، Nested Lists، List Methods | مدیریت فهرست کالا |
| 14 | تاپل‌ها و دنباله‌ها | Tuple، Packing، Unpacking، Immutability، Sequence Protocol | نمایش رکوردها و مختصات |
| 15 | دیکشنری‌ها | Dictionary، Hashing، Keys، Values، Items، Nested Dictionaries | ساخت دفترچه مخاطبان |
| 16 | مجموعه‌ها | Set، Frozenset، Union، Intersection، Difference، Hashability | حذف تکرار و مقایسه مجموعه‌ها |
| 17 | ساختمان داده‌های پیشرفته | Stack، Queue، Deque، Heap، Linked List، Tree، Graph، Counter؛ مدل ساده و پیمایش مقدماتی | مدیریت صف و اولویت |
| 18 | الگوریتم و تحلیل پیچیدگی | Big O، Time/Space Complexity، Searching، Sorting، Comprehensions | مقایسه جست‌وجو و مرتب‌سازی |

## ماژول 4 — توابع و برنامه‌نویسی تابعی

**هدف:** تجزیه برنامه به توابع و استفاده از انتزاع‌های تابعی.

[صفحه ماژول](04-Functional-Programming/README.md)

| جلسه | عنوان | سرفصل‌ها | فعالیت عملی |
| --- | --- | --- | --- |
| 19 | مبانی توابع | Definition، Parameters، Arguments، Return، Docstring | ماژول محاسبات |
| 20 | پارامترهای پیشرفته | Default، Keyword، *args، **kwargs، Positional-only، Keyword-only، mutable default | طراحی رابط توابع |
| 21 | محدوده و طول عمر متغیرها | Scope، Namespace، LEGB، global، nonlocal، Lifetime | ردیابی متغیرها |
| 22 | توابع مرتبه بالاتر | First-Class Functions، lambda، map، filter، reduce، Higher-Order Functions | پردازش مجموعه داده |
| 23 | بازگشت و حل مسائل | Recursion، Base Case، Call Stack، Backtracking، Memoization | حل مسئله بازگشتی و مقایسه با حلقه |
| 24 | Closure و Decorator | Closure، Decorator، Parameterized Decorator، functools، Pure Functions | اعتبارسنجی و ثبت زمان اجرا |

## ماژول 5 — برنامه‌نویسی شیءگرا

**هدف:** مدل‌سازی دامنه و طراحی کلاس‌های قابل توسعه.

[صفحه ماژول](05-Object-Oriented-Programming/README.md)

| جلسه | عنوان | سرفصل‌ها | فعالیت عملی |
| --- | --- | --- | --- |
| 25 | کلاس و شیء | Class، Object، Instance، self، Attributes، Methods، __init__ | مدل حساب بانکی |
| 26 | متدها و کپسوله‌سازی | Instance/Class/Static Method، Encapsulation، property، Getter/Setter | اعتبارسنجی ویژگی‌ها |
| 27 | وراثت | Inheritance، Overriding، super()، Multiple Inheritance، MRO | انواع حساب و نقش‌ها |
| 28 | چندریختی و انتزاع | Polymorphism، Duck Typing، ABC، Protocol، Composition، Aggregation | چند نوع منبع داده |
| 29 | مدل داده شیءگرا | Dunder Methods، Operator Overloading، __new__، Equality، Hashing، Dataclass، Enum، Slots | طراحی Value Object |
| 30 | طراحی شیءگرای حرفه‌ای | SOLID، Coupling، Cohesion، Design Patterns، Dependency Injection | مدیریت کتابخانه و بازآرایی |

## ماژول 6 — پایتون پیشرفته و سازوکارهای داخلی

**هدف:** شناخت قراردادهای زبان، مدیریت منابع و تفاوت تضمین زبان با جزئیات CPython.

[صفحه ماژول](06-Advanced-Python/README.md)

| جلسه | عنوان | سرفصل‌ها | فعالیت عملی |
| --- | --- | --- | --- |
| 31 | مدل حافظه پایتون | Identity، References، Mutable/Immutable، Shallow/Deep Copy، Reference Counting و GC در CPython | آزمایش Aliasing و Copy |
| 32 | Iterator و Iterable | Iterator Protocol، iter، next، StopIteration، Custom Iterator، Lazy Evaluation | ساخت پیمایشگر سفارشی |
| 33 | Generator | yield، Generator Expression، yield from، Generator Pipeline، send، close | خط لوله پردازش تنبل |
| 34 | مدیریت خطا و منابع | Exception Hierarchy، try/except/else/finally، Chaining، ExceptionGroup، with، contextlib | مدیریت چرخه عمر منبع |
| 35 | متاپروگرمینگ | Descriptor، Metaclass، Reflection، Introspection، Dynamic Attributes، __getattr__، __getattribute__ | سامانه افزونه‌پذیر |
| 36 | سیستم نوع‌دهی و اجرای داخلی | Type Hint، Generic، TypeVar، Protocol، TypedDict، mypy، AST، dis، Bytecode، CPython، PyPy | تحلیل ایستا و بررسی Bytecode |

## ماژول 7 — کتابخانه استاندارد، فایل‌ها و پایگاه داده

**هدف:** ساخت برنامه‌های ماندگار و قابل اجرا روی داده‌های واقعی.

[صفحه ماژول](07-Standard-Library/README.md)

| جلسه | عنوان | سرفصل‌ها | فعالیت عملی |
| --- | --- | --- | --- |
| 37 | ماژول و پکیج | Module، Package، Import System، __init__.py، __name__، sys.path، Circular Import | تقسیم برنامه به ماژول‌ها |
| 38 | کار با فایل‌ها | Text/Binary، Encoding، Buffering، pathlib، os، shutil، tempfile | مدیریت فایل و پشتیبان‌گیری |
| 39 | فرمت‌های ذخیره اطلاعات | CSV، JSON، XML، TOML، Pickle و امنیت، ZIP، GZIP | تبدیل و اعتبارسنجی فرمت‌ها |
| 40 | کتابخانه استاندارد | math، statistics، random، secrets، datetime، zoneinfo، itertools، collections | گزارش آماری و تاریخ‌دار |
| 41 | عبارات منظم و ابزارهای سیستمی | re، argparse، sys، subprocess، logging، Environment Variables | ابزار خط فرمان |
| 42 | پایگاه داده | SQL، SQLite، PostgreSQL، CRUD، Transaction، Index، DB-API، SQLAlchemy ORM | دفتر مالی پایگاه‌داده‌محور |

## ماژول 8 — هم‌روندی، پردازش موازی و کارایی

**هدف:** انتخاب مدل اجرایی متناسب با بار کاری و اندازه‌گیری عملکرد.

[صفحه ماژول](08-Concurrency-and-Performance/README.md)

| جلسه | عنوان | سرفصل‌ها | فعالیت عملی |
| --- | --- | --- | --- |
| 43 | معماری هم‌روندی | Process، Thread، Context Switch، Concurrency، Parallelism، CPU-bound، I/O-bound | مدل‌سازی وظایف و زمان‌بندی |
| 44 | برنامه‌نویسی چندنخی | threading، GIL و Free-threaded CPython، Lock، RLock، Semaphore، Race Condition، Deadlock | هماهنگی دسترسی مشترک |
| 45 | پردازش موازی | multiprocessing، Process Pool، IPC، Shared Memory، concurrent.futures | پردازش دسته‌ای CPU-bound |
| 46 | برنامه‌نویسی ناهمگام | Coroutine، async/await، Event Loop، Task، Future، TaskGroup، Cancellation | اجرای وظایف I/O-bound |
| 47 | شبکه و ارتباطات | Socket، TCP/IP، HTTP، HTTPS، REST، HTTP Client، WebSocket، Timeout، Retry | کلاینت HTTP محدود و مقاوم |
| 48 | بهینه‌سازی عملکرد | Benchmarking، timeit، cProfile، tracemalloc، Caching، Memory Profiling، Vectorization | مقایسه مبتنی بر اندازه‌گیری |

## ماژول 9 — مهندسی حرفه‌ای نرم‌افزار

**هدف:** تولید نرم‌افزار قابل تست، مستند، ایمن و قابل استقرار.

[صفحه ماژول](09-Software-Engineering/README.md)

| جلسه | عنوان | سرفصل‌ها | فعالیت عملی |
| --- | --- | --- | --- |
| 49 | مدیریت وابستگی‌ها و Packaging | pip، venv، uv، PyPI، pyproject.toml، Wheel، Source Distribution، Versioning | ساخت پکیج محلی |
| 50 | تست نرم‌افزار | Unit/Integration، pytest، unittest، Fixtures، Mocking، Coverage، Property-based Testing | مجموعه تست خودکار |
| 51 | دیباگ و کیفیت کد | VS Code Debugger، pdb، Breakpoint، Traceback، PEP 8، Ruff، Static Analysis، Refactoring | رفع خطا و بازآرایی با تست |
| 52 | معماری نرم‌افزار | Layered/Clean Architecture، Repository Pattern، Service Layer، Domain Modeling | جداسازی دامنه و زیرساخت |
| 53 | امنیت نرم‌افزار | Input Validation، SQL Injection، Secret Management، Secure Coding، Dependency Vulnerabilities | سخت‌سازی برنامه نمونه محلی |
| 54 | توسعه و استقرار حرفه‌ای | Git، GitHub، Docker، CI/CD، GitHub Actions، Configuration، Observability، Production Readiness | ساخت خط لوله CI و اجرای کانتینری |

## ماژول 10 — کاربردهای تخصصی و پروژه‌های نهایی

**هدف:** آشنایی عملی با مسیرهای تخصصی و یکپارچه‌سازی مهارت‌ها.

[صفحه ماژول](10-Applied-Python/README.md)

| جلسه | عنوان | سرفصل‌ها | فعالیت عملی |
| --- | --- | --- | --- |
| 55 | محاسبات علمی و تحلیل داده | NumPy، Pandas، SciPy، Matplotlib، Seaborn، Data Cleaning، EDA | تحلیل مجموعه داده عمومی |
| 56 | هوش مصنوعی و یادگیری ماشین | Scikit-learn، پیش‌پردازش، Training، Evaluation، Data Leakage، آشنایی با PyTorch و TensorFlow | مدل پایه و ارزیابی |
| 57 | توسعه وب و Backend | Django، DRF، FastAPI، REST API، Authentication، OpenAPI | API نمونه با یک فریم‌ورک |
| 58 | اتوماسیون و جمع‌آوری داده | BeautifulSoup، Playwright، Web Scraping مجاز، Excel، PDF، Email، Task Automation | گزارش‌گیری خودکار |
| 59 | رابط گرافیکی و برنامه‌های تعاملی | Tkinter، PySide6، Streamlit، Event-driven Programming، Desktop Application | رابط ساده برای ابزار داده |
| 60 | پروژه‌های نهایی و تکمیل مهارت‌ها | System Design، Architecture، Documentation، Testing، Deployment، Code Review | ارائه و ارزیابی پروژه نهایی |

## ارزیابی پیشنهادی

تمرین‌ها ۳۰٪، آزمون‌های ماژول ۲۰٪، پروژه‌های مرحله‌ای ۲۵٪، پروژه نهایی منتخب ۲۵٪. این وزن‌ها برای استفاده آموزشی پیشنهاد می‌شوند و الزام رسمی نیستند.
