# منابع جلسه ششم

[جزوه](README.md)

## مستندات اصلی Python 3.14

- [Data Model](https://docs.python.org/3.14/reference/datamodel.html) — هویت، نوع، مقدار و تغییرپذیری.
- [Execution Model](https://docs.python.org/3.14/reference/executionmodel.html) — binding و scope.
- [Simple Statements](https://docs.python.org/3.14/reference/simple_stmts.html) — انتساب، augmented assignment و del.
- [Expressions](https://docs.python.org/3.14/reference/expressions.html) — مقایسه و identity.
- [Built-in Types](https://docs.python.org/3.14/library/stdtypes.html) — رفتار ظرف‌ها.
- [Built-in Functions](https://docs.python.org/3.14/library/functions.html) — id، type، isinstance.
- [copy](https://docs.python.org/3.14/library/copy.html) — shallow/deep و memo.
- [sys](https://docs.python.org/3.14/library/sys.html) — شمارنده ارجاع، intern و getsizeof.
- [gc](https://docs.python.org/3.14/library/gc.html) — رابط جمع‌آوری چرخه‌ای؛ نسخه دقیق نصب‌شده را بررسی کنید.
- [weakref](https://docs.python.org/3.14/library/weakref.html) — ارجاع ضعیف.
- [tracemalloc](https://docs.python.org/3.14/library/tracemalloc.html) — مشاهده تخصیص‌های حافظه Python.
- [typing](https://docs.python.org/3.14/library/typing.html) — annotation و ابزارهای نوع.
- [annotationlib](https://docs.python.org/3.14/library/annotationlib.html) — ارزیابی و introspection annotation در 3.14.
- [What’s New in Python 3.14](https://docs.python.org/3.14/whatsnew/3.14.html) — تغییرات نسخه و patchهای GC.
- [Python Tutorial — Classes](https://docs.python.org/3.14/tutorial/classes.html) — namespace و scope.
- [Programming FAQ](https://docs.python.org/3.14/faq/programming.html) — مسائل رایج argument و assignment.

## PEP و منابع پیاده‌سازی

- [PEP 8](https://peps.python.org/pep-0008/) — سبک، None و مقایسه.
- [PEP 484](https://peps.python.org/pep-0484/) — Type Hints.
- [PEP 526](https://peps.python.org/pep-0526/) — annotation متغیر.
- [PEP 649](https://peps.python.org/pep-0649/) و [PEP 749](https://peps.python.org/pep-0749/) — deferred annotations.
- [PEP 683](https://peps.python.org/pep-0683/) — immortal objects.
- [PEP 703](https://peps.python.org/pep-0703/) — CPython free-threaded.
- [CPython source](https://github.com/python/cpython) — برای مطالعه دقیق caching و سازوکار داخلی، شاخه نسخه نصب‌شده را انتخاب کنید.

## کتاب‌های مکمل

- Luciano Ramalho, *Fluent Python*, 2nd edition — فصل‌های data model و object references.
- Mark Lutz, *Learning Python* — نام‌ها، اشیا و assignment.
- Allen B. Downey, *Think Python* — لیست‌ها، aliasing و توابع.
- John Guttag, *Introduction to Computation and Programming Using Python* — مدل برنامه و تغییرپذیری.

مطالعه کامل منابع برای پایان این جلسه ضروری نیست؛ ابتدا جزوه و آزمایش‌ها را انجام دهید. مطالب جزوه تألیف آموزشی هستند. منابع اصلی مدل داده، copy، execution model، sys و تغییرات 3.14 هنگام تدوین بررسی شدند؛ همه پیوندهای تکمیلی به طور جداگانه آزمایش نشده‌اند.
