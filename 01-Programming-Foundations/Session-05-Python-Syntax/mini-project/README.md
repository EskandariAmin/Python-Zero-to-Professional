# پروژه عملی — Python Source Inspector

[بازگشت به جزوه](../README.md)

## هدف و قرارداد

این ابزار خط فرمان یک فایل محلی و قابل اعتماد را بدون import یا اجرای محتوای آن تحلیل می‌کند. با استفاده از کتابخانه استاندارد، ابتدا Encoding و محدودیت حجم را بررسی می‌کند؛ سپس compile و بعد AST و Tokenization را انجام می‌دهد. انتخاب compile پیش از tokenize عمداً انجام شده است، زیرا ابزار عمومی tokenize برای ورودی نحوی نامعتبر تضمین رفتار ندارد. موفقیت گزارش یعنی بررسی‌های ساختاری در نسخه فعلی مفسر موفق بوده‌اند؛ نه اینکه فایل از نظر منطقی درست، بدون استثنا یا امن است.

**ورودی:** مسیر فایل منبع، حداکثر ۱۲۸ KiB روی دیسک و حداکثر همین حجم پس از نمایش UTF-8. **خروجی:** خلاصه متن یا JSON؛ وضعیت، مرحله، شمارش انواع توکن و گره AST، تعداد Statementهای سطح ماژول، خطوط فیزیکی، Docstring ماژول و هشدارها. در شکست، نوع و متن خطا و در صورت وجود شماره خط و ستون گزارش می‌شود. خروجی ۰ برای بررسی موفق، ۱ برای شکست تحلیل ساختار، ۲ برای مشکل ورودی یا آرگومان CLI است.

```mermaid
flowchart TD
    A[CLI path] --> B[Bounded file read]
    B --> C[Detect encoding and decode]
    C --> D[Compile without execution]
    D --> E[AST and tokenize]
    E --> F[Count and report]
    B -->|Input error| G[Exit 2]
    C -->|Input error| G
    D -->|Syntax error| H[Exit 1]
    E -->|Analysis error| H
    F --> I[Exit 0]
```

## اجرا

از پوشه جلسه (نه ریشه مخزن):

```bash
python mini-project/source_inspector.py examples/06_indentation.py
python mini-project/source_inspector.py examples/06_indentation.py --json
python -m unittest discover -s mini-project -p "test_*.py" -v
```

خروجی متنی نمونه در CPython 3.13.5:

```text
Syntax and compile checks: PASS
Top-level statements: 3
Token counts: {'DEDENT': 2, 'ENDMARKER': 1, 'INDENT': 2, 'NAME': 8, 'NEWLINE': 6, 'NUMBER': 3, 'OP': 11, 'STRING': 3}
AST node counts: {'Assign': 1, 'Call': 3, 'Compare': 2, 'Constant': 6, 'Expr': 3, 'GtE': 2, 'If': 2, 'Load': 5, 'Module': 1, 'Name': 6, 'Store': 1}
```

۳ دستور سطح ماژول شامل انتساب score، شرط بیرونی و print آخر هستند. شرط داخلی نیز در شمارش تمام گره‌ها دیده می‌شود. توکن NAME شامل کلیدواژه‌ها هم هست، پس ۸ به معنی ۸ متغیر نیست. شمارش گره‌های Context نیز در node_counts وجود دارد؛ مجموع گره‌ها معیار پیچیدگی چرخه‌ای نیست. توکن‌های ENDMARKER، NL و COMMENT در شمارش حفظ می‌شوند؛ generate_tokens توکن ENCODING تولید نمی‌کند. خطوط فیزیکی با LF پس از نرمال‌سازی CRLF و CR شمارش می‌شوند. ستون خطای SyntaxError از خود مفسر می‌آید و با col_offset AST یا ستون tokenize لزوماً یکسان نیست.

## آزمایش خطا

فایل `broken.txt` را در پوشه موقت یا شخصی بسازید و فقط متن `return 1` را داخل آن قرار دهید. پسوند در این ابزار اهمیتی ندارد و عمداً فایل نامعتبر را در پوشه مثال‌های اصلی نگذاشته‌ایم. سپس مسیر آن را به ابزار بدهید. انتظار: `compile: SyntaxError: 'return' outside function` (متن دقیق نسخه‌محور) و exit code 1. اگر فایل محتوای `raise RuntimeError("not executed")` داشته باشد، گزارش موفق است زیرا متن هدف اجرا نشده است.

## تشریح معماری

- `inspect_file`: خواندن محدود، تشخیص Encoding با `tokenize.detect_encoding` و decode؛ هیچ import از فایل هدف انجام نمی‌شود. خطاهای فایل به گزارش ساخت‌یافته تبدیل می‌شوند.
- `inspect_source`: تابع تحلیل با ورودی رشته، مستقل از CLI؛ `compile` با `dont_inherit=True` اثر future flags فراخواننده را بر دستور زبان هدف کاهش می‌دهد. Code Object ساخته‌شده دور ریخته می‌شود؛ هیچ exec یا eval وجود ندارد. AST و Tokenها با Counter خلاصه می‌شوند.
- `failure`: قرارداد گزارش مشترک برای انواع خطا.
- `main`: دریافت آرگومان، نمایش گزارش و انتخاب exit code. محافظ `__name__` امکان import این ابزار در تست را بدون شروع CLI فراهم می‌کند.

## تست و معیار پذیرش

| دسته | مثال |
| --- | --- |
| مسیر موفق | انتساب، متن Unicode، فایل خالی، Docstring |
| نحوی و زمینه‌ای | colon جاافتاده، IndentationError، return خارج تابع |
| Token و AST | شمارش NAME، COMMENT، BinOp و خطوط منطقی |
| ورودی فایل | Latin-1 اعلام‌شده، فایل ناموجود، Encoding نامعتبر، فایل بیش‌ازحد بزرگ |
| عدم اجرا | متن raise و ایجاد فایل نشانگر؛ هیچ فایل نشانگری ساخته نمی‌شود |
| CLI | JSON قابل parse و exit codeهای ۰، ۱، ۲ |

هر ۱۸ تست پروژه در محیط CPython 3.13.5 موفق بودند. Python 3.14 در محیط تهیه بسته نصب نبود. تست‌ها عمداً به نام opcodeهای خصوصی وابسته نیستند. فایل کد [source_inspector.py](source_inspector.py) و [test_source_inspector.py](test_source_inspector.py) را مطالعه کنید.

## ملاحظات امنیت، حریم خصوصی و کارایی

این ابزار Sandbox و تحلیل‌گر امنیتی نیست؛ `compile` و `ast.parse` می‌توانند در مواجهه با ورودی پیچیده منابع مصرف کنند. محدودیت حجم جایگزین محدودیت CPU، RAM، زمان و ایزوله‌سازی فرایند برای ورودی مهاجم نیست. فقط فایل محلی آموزشی و قابل اعتماد (فایل عادی، نه device یا pipe) را تحلیل کنید. گزارش ممکن است متن خطا و Docstring حساس داشته باشد؛ پیش از اشتراک بررسی کنید. تحلیل در حافظه انجام می‌شود و هیچ فایل cache یا فایل هدف جدیدی ایجاد نمی‌کند. در مدل ساده، شمارش توکن و گره‌ها خطی در تعداد عناصر نمایش است؛ این ادعا درباره همه هزینه‌های parsing و compilation نیست. نگهداری همه توکن‌ها و AST حافظه مصرف می‌کند؛ بهینه‌سازی streaming تمرین توسعه‌ای است.

## توسعه پیشنهادی

۱. گزارش تعداد تابع‌ها و کلاس‌ها را اضافه کنید. ۲. هشدار آموزشی shadowing برای نام list را فقط به‌عنوان heuristic اضافه کنید؛ همه حالات را تشخیص نمی‌دهد. ۳. یک تست برای فایل UTF-8 با BOM اضافه کنید. ۴. تفاوت گزارش AST را بین نسخه‌های Python بررسی کنید. برای هر تغییر، ابتدا Test Case و قرارداد خروجی تعریف کنید.
