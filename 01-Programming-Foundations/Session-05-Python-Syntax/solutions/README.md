# پاسخ تشریحی تمرین‌های جلسه پنجم

[بازگشت به جزوه](../README.md) · [تمرین‌ها](../exercises/README.md)

پاسخ‌ها یک راه‌حل پیشنهادی‌اند؛ در صورت تفاوت نسخه، ساختار AST و نام opcodeها را بر اساس نقش آن‌ها مقایسه کنید.

## پاسخ 01 — تشخیص مراحل خطا

اولی SyntaxError و پیش از اجرای واحد کامپایل است؛ دومی هنگام اجرا ZeroDivisionError دارد؛ سومی از نظر نحوی و اجرا معتبر ولی با قرارداد جمع ناسازگار است؛ چهارمی ۵ چاپ می‌کند. خطای منطقی الزاماً استثنا ندارد و با تست خروجی و مشخصات مسئله کشف می‌شود.


## پاسخ 02 — انتخاب شناسه

total_price معتبر و خواناست. 2price با رقم آغاز می‌شود، unit-price شامل عملگر منفی است، class کلیدواژه سخت است. match یک Soft Keyword است و بیرون زمینه خاص نام معتبر است. نمره طبق قواعد Unicode معتبر است. print نیز نام معتبر ولی بازتعریف آن built-in را پنهان می‌کند.

```python
import keyword
for name in ["total_price", "2price", "class", "match", "نمره", "unit-price", "print"]:
    print(name, name.isidentifier() and not keyword.iskeyword(name))
```


## پاسخ 03 — نوع مقدارها

0x10 مقدار صحیح ۱۶؛ 1_000 صحیح ۱۰۰۰؛ "16" رشته؛ b"16" دو بایت ASCII؛ (16) عدد؛ (16,) تاپل تک‌عضوی؛ {} دیکشنری خالی؛ True از نوع bool است. bool زیرکلاس int است ولی معنای منطقی دارد.

```python
for value in [0x10, 1_000, "16", b"16", (16), (16,), {}, True]:
    print(repr(value), type(value).__name__)
```


## پاسخ 04 — عبارت و دستور

اول Assign با BinOp در سمت راست؛ دوم Expr شامل Call؛ سوم If مرکب با شرط Name و بدنه Pass؛ چهارم Expr شامل NamedExpr. اگر x=5 باشد فراخوانی اول ۵ چاپ می‌کند و None برمی‌گرداند؛ چاپ result برابر None است.

```python
import ast
x = 5
result = print(x)
print(result)
for source in ("x = 2 + 3", "print(x)", "if x: pass", "(n := 4)"):
    print(type(ast.parse(source).body[0]).__name__)
```


## پاسخ 05 — تورفتگی و خروجی

برای ۹ شرط بیرونی False و کل بدنه رد می‌شود، فقط End. برای ۱۸ هر دو شرط True و به‌ترتیب Passed، Excellent و End. خط End در سطح صفر است و به هیچ شرطی وابسته نیست.


## پاسخ 06 — توکن‌سازی دستی

NAME answer، OP =، NUMBER 2، OP +، NUMBER 3، COMMENT، NEWLINE و ENDMARKER. ابزار generate_tokens توکن ENCODING ندارد.

```python
import io
import tokenize
source = "answer = 2 + 3  # sum\n"
for t in tokenize.generate_tokens(io.StringIO(source).readline):
    print(tokenize.tok_name[t.type], repr(t.string))
```


## پاسخ 07 — خط منطقی

چهار خط فیزیکی و دو خط منطقی وجود دارد. درون پرانتز ادامه ضمنی فعال است و تورفتگی سطح بلوک ایجاد نمی‌کند. در ابزار tokenize دو NL و دو NEWLINE برای متن با newline پایانی مشاهده می‌شود؛ INDENT نداریم. خروجی ۵ است.


## پاسخ 08 — Docstring واقعی

فقط نخستین رشته مستقل بدنه Docstring است. رشته دیگر یک Expression Statement است و توضیح محسوب نمی‌شود.

```python
def area(width, height):
    """Return rectangle area."""
    # The dimensions use the same unit.
    "Not a docstring"
    return width * height

print(area.__doc__)
print(area(3, 4))
```
خروجی Return rectangle area. و 12 است. در حالت -OO نباید به مقدار __doc__ تکیه کرد.


## پاسخ 09 — تقدم و Trace Table

ابتدا توان 4**2=16، سپس 3*16=48، در پایان 2+48=50. عبارت `(2 + 3) * 4 ** 2` حاصل ۸۰ دارد.

| مرحله | مقدار اولیه | مقدار پس از عملیات |
| --- | --- | --- |
| ۱ | 4 ** 2 | 16 |
| ۲ | 3 * 16 | 48 |
| ۳ | 2 + 48 | 50 |

```python
print(2 + 3 * 4 ** 2)
print((2 + 3) * 4 ** 2)
```


## پاسخ 10 — نقطه ورود

تابع را در سطح ماژول تعریف می‌کنیم و فراخوانی را داخل شرط می‌گذاریم. با ذخیره در greet.py، `python greet.py` چاپ می‌کند و `python -c "import greet"` چاپ نمی‌کند؛ `greet.main()` بعد از import می‌تواند چاپ کند.

```python
def main():
    print("Hello")

if __name__ == "__main__":
    main()
```


## پاسخ 11 — تحلیل AST

ریشه Module و فرزند Assign؛ هدف Name result با Store. سمت راست BinOp با Mult است، سمت چپ آن BinOp با Add و دو Name با Load و سمت راست Constant 2 است.

```mermaid
flowchart TD
    M[Module] --> A[Assign]
    A --> T[Name result Store]
    A --> B[BinOp Mult]
    B --> C[BinOp Add]
    B --> D[Constant 2]
    C --> E[Name a Load]
    C --> F[Name b Load]
```

```python
import ast
print(ast.dump(ast.parse("result = (a + b) * 2"), indent=2))
```


## پاسخ 12 — AST در برابر compile

return خارج تابع و break خارج حلقه. درخت نماینده ساختار است، اما تحلیل زمینه باید محدودیت محل استفاده را نیز بررسی کند.

```python
import ast
for source in ("return 1", "break"):
    print(ast.dump(ast.parse(source)))
    try:
        compile(source, "<exercise>", "exec")
    except SyntaxError as exc:
        print(type(exc).__name__, exc.msg)
```


## پاسخ 13 — حالت‌های compile

exec هر دو را به‌عنوان دستور/عبارت در ماژول می‌پذیرد؛ eval فقط عبارت دوم؛ single هر دو را به‌صورت ورودی تک‌دستور تعاملی می‌پذیرد. Code Object ساخته می‌شود ولی اجرا نمی‌شود.

```python
for source in ("x = 3", "2 + 3"):
    for mode in ("exec", "eval", "single"):
        try:
            print(source, mode, type(compile(source, "<exercise>", mode)).__name__)
        except SyntaxError:
            print(source, mode, "SyntaxError")
```


## پاسخ 14 — مدل پشته و Bytecode

پشته ابتدا خالی است؛ بارگذاری a: [2]؛ b: [2,3]؛ جمع: [5]؛ c: [5,4]؛ ضرب: [20]؛ بازگشت: [] و نتیجه ۲۰. این مدل الزاماً مطابق یک opcode برای هر عمل در نسخه واقعی نیست.

```python
import dis
def calculate(a, b, c):
    return (a + b) * c
print(calculate(2, 3, 4))
dis.dis(calculate)
```


## پاسخ 15 — cache و بهینه‌سازی

اجرای مستقیم فایل اصلی معمولاً cache خود فایل را نمی‌سازد؛ importها ممکن است بسازند. cache هزینه کامپایل هنگام بارگذاری را کم می‌کند نه الزاماً زمان اجرای الگوریتم. -B از نوشتن خودکار cache در import جلوگیری می‌کند. -O حذف assert و رفتار وابسته به __debug__ را ممکن می‌کند؛ -OO علاوه بر آن Docstringها را حذف می‌کند. هیچ‌کدام Sandbox نیستند.


## پاسخ 16 — رفع SyntaxError

علامت : در پایان header جا افتاده است. تورفتگی بدنه را حفظ می‌کنیم.

```python
for score in (9, 10):
    if score >= 10:
        print("Passed")
    else:
        print("Failed")
```
خروجی Failed سپس Passed است. تست مرزی نشان می‌دهد ۱۰ شامل قبولی است.


## پاسخ 17 — رفع خطای نام و منطق

total در مسیر False تعریف نمی‌شود و در ماژول NameError رخ می‌دهد. چون قرارداد تعداد نامنفی است، شرط برای محاسبه ضروری نیست؛ برای تعداد منفی ورودی رد می‌شود.

```python
for quantity in (0, 3):
    if quantity < 0:
        raise ValueError("Negative quantity")
    total = 50 * quantity
    print(total)
```
خروجی ۰ و ۱۵۰ است. تنها مقداردهی ساختگی بدون توجه به قرارداد ممکن بود خطای منطق را پنهان کند.


## پاسخ 18 — رفع TypeError و Shadowing

نام list به یک شیء لیست ارجاع یافته و built-in list را پنهان کرده است. شیء list قابل فراخوانی نیست؛ TypeError رخ می‌دهد. تبدیل به رشته هدف را حل نمی‌کند. نام متغیر را عوض کنید؛ در REPL تازه شروع کنید یا binding اشتباه را حذف کنید.

```python
items = [1, 2]
print(list("ab"))
print(items)
```
خروجی ['a', 'b'] و [1, 2] است.


## پاسخ 19 — تحلیل موقعیت Unicode

چهار حرف فارسی هرکدام دو بایت UTF-8 دارند. ستون کاراکتری ۷ و offset بایتی ۱۱ است (۴ حرف + فاصله + = + فاصله). برای تبدیل offset AST به تعداد نویسه، بخش بایتی UTF-8 تا offset را decode و len بگیرید؛ نمایش واقعی caret همچنان به bidi و عرض grapheme وابسته است.

```python
import ast
import io
import tokenize
source = "نمره = 15"
number = next(t for t in tokenize.generate_tokens(io.StringIO(source).readline) if t.type == tokenize.NUMBER)
offset = ast.parse(source).body[0].value.col_offset
print(number.start[1], offset)
print(len(source.encode("utf-8")[:offset].decode("utf-8")))
```


## پاسخ 20 — طراحی تحلیل‌گر بدون اجرا

مسیر پیشنهادی: خواندن با محدودیت حجم و Encoding درست، compile بدون اجرا برای بررسی زمینه، ast.parse و tokenize روی متن معتبر، سپس شمارش. خطای خواندن و SyntaxError جدا گزارش شوند. تست‌های ضروری: فایل خالی، return خارج تابع، متن فارسی و کد دارای اثر جانبی که باید اجرا نشود. نسخه زیر فقط رشته‌های ثابت کوچک را تحلیل می‌کند؛ نسخه کامل در پروژه با کنترل حجم و خطاهای فایل موجود است.

```python
import ast
import io
import tokenize

def summarize(source):
    compile(source, "<exercise>", "exec", dont_inherit=True)
    tree = ast.parse(source)
    tokens = tokenize.generate_tokens(io.StringIO(source).readline)
    return {"comments": sum(t.type == tokenize.COMMENT for t in tokens),
            "ifs": sum(isinstance(n, ast.If) for n in ast.walk(tree))}

print(summarize("# note\nif True:\n    raise RuntimeError()\n"))
print(summarize(""))
try:
    summarize("return 1")
except SyntaxError as exc:
    print(type(exc).__name__)
```
خروجی اول ۱ توضیح و ۱ If، دوم صفر و صفر و سوم SyntaxError است. وجود raise مانع تحلیل نیست و چون هیچ exec انجام نمی‌شود استثنای زمان اجرا رخ نمی‌دهد. تحلیل موفق تضمین امنیت یا درستی رفتار نیست.

