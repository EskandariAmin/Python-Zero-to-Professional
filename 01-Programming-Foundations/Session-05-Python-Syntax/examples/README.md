# مثال‌های اجرایی جلسه پنجم

[بازگشت به جزوه](../README.md)

از پوشه جلسه اجرا کنید. خروجی‌های ثبت‌شده با CPython 3.13.5 هستند؛ نسخه، opcode، مسیر و برخی نمایش‌ها ممکن است متفاوت باشند. مثال ۱۶ در نسخه 3.13 پیام عدم پشتیبانی چاپ می‌کند.

## 01. Encoding و تفاوت متن و بایت

[فایل اجرایی](01_source_encoding.py)

```bash
python examples/01_source_encoding.py
```

```python
# -*- coding: utf-8 -*-
message = "سلام"
print(message)
print(len(message), len(message.encode("utf-8")))
print(message.encode("utf-8").hex())
```

**خروجی ثبت‌شده:**

```text
سلام
4 8
d8b3d984d8a7d985
```

**تشریح:** رشته چهار code point دارد؛ encode آن را به هشت بایت UTF-8 تبدیل می‌کند. hex نمایش خوانای بایت‌هاست.

**تمرین تکمیلی:** متن را به Aس تغییر دهید و طول‌ها را پیش‌بینی کنید.

## 02. شناسه و کلیدواژه

[فایل اجرایی](02_identifiers.py)

```bash
python examples/02_identifiers.py
```

```python
import keyword

for name in ("total", "2total", "class", "match", "type", "نمره", "price-total"):
    print(name, name.isidentifier(), keyword.iskeyword(name), keyword.issoftkeyword(name))
```

**خروجی ثبت‌شده:**

```text
total True False False
2total False False False
class True True False
match True False True
type True False True
نمره True False False
price-total False False False
```

**تشریح:** سه ستون بولی به‌ترتیب شکل شناسه، کلیدواژه سخت و کلیدواژه نرم‌اند؛ class شکل معتبر ولی نام ممنوع است.

**تمرین تکمیلی:** نام print و _ و Total را بررسی کنید.

## 03. Literalها و displayها

[فایل اجرایی](03_literals.py)

```bash
python examples/03_literals.py
```

```python
values = [42, 0b101010, 0x2A, 1_000, 1e-3, 2j, "42", b"42", True, None, (5,), {}, {1, 2}]
for value in values:
    print(repr(value), type(value).__name__)
```

**خروجی ثبت‌شده:**

```text
42 int
42 int
42 int
1000 int
0.001 float
2j complex
'42' str
b'42' bytes
True bool
None NoneType
(5,) tuple
{} dict
{1, 2} set
```

**تشریح:** repr شکل نمایشی و type نوع شیء را گزارش می‌دهد. سه نمایش عدد ۴۲ نوع یکسان دارند.

**تمرین تکمیلی:** (5) و (5,) را مقایسه کنید.

## 04. تقدم و ترتیب ارزیابی

[فایل اجرایی](04_precedence.py)

```bash
python examples/04_precedence.py
```

```python
def mark(label, value):
    print(label)
    return value


print(2 + 3 * 4, (2 + 3) * 4)
print(mark("a", 2) + mark("b", 3) * mark("c", 4))
print(2 ** 3 ** 2)
```

**خروجی ثبت‌شده:**

```text
14 20
a
b
c
14
512
```

**تشریح:** ابتدا a سپس b و c ارزیابی می‌شوند؛ حاصل ضرب قبل از جمع اعمال می‌شود. توان راست‌گراست.

**تمرین تکمیلی:** پرانتز را تغییر دهید و ترتیب چاپ برچسب‌ها را بررسی کنید.

## 05. Expression و Statement

[فایل اجرایی](05_expressions.py)

```bash
python examples/05_expressions.py
```

```python
import ast

x = 2 + 3
result = print(x)
print(result)
for source in ("x = 5", "x + 1", "(n := 5)", "if x: pass"):
    node = ast.parse(source).body[0]
    print(source, type(node).__name__)
```

**خروجی ثبت‌شده:**

```text
5
None
x = 5 Assign
x + 1 Expr
(n := 5) Expr
if x: pass If
```

**تشریح:** هر خط مستقل یک statement در Module است؛ عبارت مستقل در Expr بسته‌بندی می‌شود. print مقدار None بازمی‌گرداند.

**تمرین تکمیلی:** AST گره Expr برای n := 5 را با ast.dump بررسی کنید.

## 06. تورفتگی و بلوک‌های تودرتو

[فایل اجرایی](06_indentation.py)

```bash
python examples/06_indentation.py
```

```python
score = 15
if score >= 10:
    print("Passed")
    if score >= 18:
        print("Excellent")
print("Finished")
```

**خروجی ثبت‌شده:**

```text
Passed
Finished
```

**تشریح:** شرط داخلی نادرست است ولی خط آخر بیرون هر دو بلوک اجرا می‌شود.

**تمرین تکمیلی:** score را 9 و 18 کنید؛ خروجی‌ها را قبل از اجرا بنویسید.

## 07. خط منطقی و NL

[فایل اجرایی](07_logical_lines.py)

```bash
python examples/07_logical_lines.py
```

```python
import io
import tokenize

source = "total = (\n    120 * 2\n    + 50 * 3\n)\n"
for item in tokenize.generate_tokens(io.StringIO(source).readline):
    if item.type in (tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT):
        print(tokenize.tok_name[item.type], item.start)
total = (
    120 * 2
    + 50 * 3
)
print(total)
```

**خروجی ثبت‌شده:**

```text
NL (1, 9)
NL (2, 11)
NL (3, 12)
NEWLINE (4, 1)
390
```

**تشریح:** خطوط داخل پرانتز NL دارند، نه INDENT. انتهای عبارت کامل NEWLINE دارد.

**تمرین تکمیلی:** عبارت را در یک خط بنویسید و توکن‌ها را مقایسه کنید.

## 08. توضیح و Docstring

[فایل اجرایی](08_docstrings.py)

```bash
python examples/08_docstrings.py
```

```python
"""Module documentation."""


def total(price, quantity):
    """Return the invoice total."""
    # Multiply unit price by quantity.
    return price * quantity


print(__doc__)
print(total.__doc__)
print(total(120, 3))
```

**خروجی ثبت‌شده:**

```text
Module documentation.
Return the invoice total.
360
```

**تشریح:** اولین رشته ماژول و تابع Docstring است؛ توضیح # به __doc__ تبدیل نمی‌شود.

**تمرین تکمیلی:** با python -OO همین فایل را اجرا کنید و خروجی را مقایسه کنید.

## 09. تحلیل واژگانی

[فایل اجرایی](09_tokenizer.py)

```bash
python examples/09_tokenizer.py
```

```python
import io
import tokenize

source = "total = price * 3  # invoice\n"
for item in tokenize.generate_tokens(io.StringIO(source).readline):
    print(tokenize.tok_name[item.type], repr(item.string), item.start, item.end)
```

**خروجی ثبت‌شده:**

```text
NAME 'total' (1, 0) (1, 5)
OP '=' (1, 6) (1, 7)
NAME 'price' (1, 8) (1, 13)
OP '*' (1, 14) (1, 15)
NUMBER '3' (1, 16) (1, 17)
COMMENT '# invoice' (1, 19) (1, 28)
NEWLINE '\n' (1, 28) (1, 29)
ENDMARKER '' (2, 0) (2, 0)
```

**تشریح:** ستون‌ها از صفر و خط‌ها از یک شماره‌گذاری می‌شوند. توضیح نیز در ابزار عمومی دیده می‌شود.

**تمرین تکمیلی:** رشته "a # b" را به‌عنوان مقدار قرار دهید؛ # توکن جدا نیست.

## 10. خطای کامپایل و زمان اجرا

[فایل اجرایی](10_error_phases.py)

```bash
python examples/10_error_phases.py
```

```python
cases = ["if True\n    pass", "if True:\npass", "return 1", "1 / 0", "missing_name", "'2' + 3", "int('abc')"]
for source in cases:
    try:
        code = compile(source, "<lesson>", "exec")
    except SyntaxError as exc:
        print("compile:", type(exc).__name__, repr(source))
        continue
    try:
        # Only fixed, instructor-authored examples; never user input.
        exec(code, {})
    except (NameError, TypeError, ValueError, ZeroDivisionError) as exc:
        print("runtime:", type(exc).__name__, repr(source))
```

**خروجی ثبت‌شده:**

```text
compile: SyntaxError 'if True\n    pass'
compile: IndentationError 'if True:\npass'
compile: SyntaxError 'return 1'
runtime: ZeroDivisionError '1 / 0'
runtime: NameError 'missing_name'
runtime: TypeError "'2' + 3"
runtime: ValueError "int('abc')"
```

**تشریح:** ابتدا compile انجام می‌شود و در صورت شکست به مورد بعد می‌رویم. exec فقط روی متن‌های ثابت آموزشی اجرا می‌شود؛ نه فایل یا ورودی کاربر.

**تمرین تکمیلی:** بدنه خالی تابع را به cases اضافه کنید و مرحله خطا را پیش‌بینی کنید.

## 11. ساختار AST و بررسی زمینه

[فایل اجرایی](11_ast.py)

```bash
python examples/11_ast.py
```

```python
import ast

print(ast.dump(ast.parse("total = price * 3"), indent=2))
print(ast.dump(ast.parse("2 + 3 * 4", mode="eval"), indent=2))
print(ast.dump(ast.parse("return 1")))
try:
    compile("return 1", "<lesson>", "exec")
except SyntaxError as exc:
    print(type(exc).__name__, exc.msg)
```

**خروجی ثبت‌شده:**

```text
Module(
  body=[
    Assign(
      targets=[
        Name(id='total', ctx=Store())],
      value=BinOp(
        left=Name(id='price', ctx=Load()),
        op=Mult(),
        right=Constant(value=3)))])
Expression(
  body=BinOp(
    left=Constant(value=2),
    op=Add(),
    right=BinOp(
      left=Constant(value=3),
      op=Mult(),
      right=Constant(value=4))))
Module(body=[Return(value=Constant(value=1))])
SyntaxError 'return' outside function
```

**تشریح:** Module شامل Assign است و Nameهای مقصد و مبدا Context متفاوت دارند. return خارج تابع در کامپایل رد می‌شود.

**تمرین تکمیلی:** پرانتز دور جمع اضافه کنید و درخت را مقایسه کنید.

## 12. Code Object و dis

[فایل اجرایی](12_bytecode.py)

```bash
python examples/12_bytecode.py
```

```python
import dis


def add(a, b):
    return a + b


def constant():
    return 2 + 3


print(add(2, 3), constant())
print(add.__code__.co_varnames)
print(add.__code__.co_consts)
dis.dis(add)
dis.dis(constant)
```

**خروجی ثبت‌شده:**

```text
5 5
('a', 'b')
(None,)
  4           RESUME                   0

  5           LOAD_FAST_LOAD_FAST      1 (a, b)
              BINARY_OP                0 (+)
              RETURN_VALUE
  8           RESUME                   0

  9           RETURN_CONST             1 (5)
```

**تشریح:** Code Object نام‌های محلی را در خود دارد. dis در تابع ثابت معمولاً بارگذاری ۵ را نشان می‌دهد؛ خروجی دقیق نسخه‌محور است.

**تمرین تکمیلی:** عملگر جمع را به ضرب تغییر دهید و dis را مقایسه کنید.

## 13. ساخت cache بدون اجرای فایل

[فایل اجرایی](13_pyc.py)

```bash
python examples/13_pyc.py
```

```python
import importlib.util
import py_compile
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as directory:
    source = Path(directory) / "sample.py"
    source.write_text('raise RuntimeError("not executed")\n', encoding="utf-8")
    cache = Path(py_compile.compile(str(source), doraise=True))
    print(cache.parent.name)
    print(cache.name)
    print(cache.exists())
    print(cache == Path(importlib.util.cache_from_source(str(source))))
```

**خروجی ثبت‌شده:**

```text
__pycache__
sample.cpython-313.pyc
True
True
```

**تشریح:** متن هدف اگر اجرا شود خطا می‌دهد، اما py_compile صرفاً کامپایل می‌کند. TemporaryDirectory فایل‌ها را پس از خروج پاک می‌کند.

**تمرین تکمیلی:** در نام فایل cache به tag نسخه توجه کنید.

## 14. محافظ نقطه ورود

[فایل اجرایی](14_entrypoint.py)

```bash
python examples/14_entrypoint.py
```

```python
def main():
    print("Application started")


if __name__ == "__main__":
    main()
```

**خروجی ثبت‌شده:**

```text
Application started
```

**تشریح:** وقتی فایل مستقیم اجرا شود main فراخوانی می‌شود. در import فقط تعریف انجام می‌شود.

**تمرین تکمیلی:** از پوشه جلسه python -c "import runpy; runpy.run_path('examples/14_entrypoint.py', run_name='demo')" را اجرا کنید؛ خروجی چاپ نمی‌شود.

## 15. تخصصی‌سازی CPython

[فایل اجرایی](15_adaptive.py)

```bash
python examples/15_adaptive.py
```

```python
import dis
import platform


def add(a, b):
    return a + b


if platform.python_implementation() == "CPython":
    print("Before:")
    dis.dis(add, adaptive=True)
    for _ in range(10_000):
        add(2, 3)
    print("After:")
    dis.dis(add, adaptive=True)
else:
    print("CPython-specific demonstration skipped")
```

**خروجی ثبت‌شده:**

```text
Before:
  5           RESUME                   0

  6           LOAD_FAST_LOAD_FAST      1 (a, b)
              BINARY_OP                0 (+)
              RETURN_VALUE
After:
  5           RESUME_CHECK             0

  6           LOAD_FAST_LOAD_FAST      1 (a, b)
              BINARY_OP_ADD_INT        0 (+)
              RETURN_VALUE
```

**تشریح:** اجرای مکرر ممکن است باعث تخصصی‌سازی شود؛ تغییر opcode تضمین‌شده نیست و زمان‌سنجی انجام نشده است.

**تمرین تکمیلی:** نوع عملوند را به str تغییر دهید؛ تغییر نمایش را بررسی کنید.

## 16. t-string در 3.14 و سازگاری نسخه

[فایل اجرایی](16_template_strings.py)

```bash
python examples/16_template_strings.py
```

```python
import ast
import sys

source = 't"Hello, {name}!"'
if sys.version_info >= (3, 14):
    print(ast.dump(ast.parse(source, mode="eval"), indent=2))
else:
    print("t-strings require Python 3.14 or newer")
```

**خروجی ثبت‌شده:**

```text
t-strings require Python 3.14 or newer
```

**تشریح:** متن t-string به‌صورت رشته نگهداری می‌شود تا فایل در 3.13 قابل parse باشد؛ مسیر جدید در 3.14 AST را بدون اجرای متن هدف بررسی می‌کند.

**تمرین تکمیلی:** در 3.14 نمونه Template را در جزوه اجرا کنید؛ تفاوت با f-string را توضیح دهید.

## 17. حالت‌های compile و بهینه‌سازی

[فایل اجرایی](17_compile_modes.py)

```bash
python examples/17_compile_modes.py
```

```python
import ast

for mode, source in (("exec", "x = 5"), ("eval", "2 + 3"), ("single", "2 + 3")):
    tree = ast.parse(source, mode=mode)
    code = compile(source, "<lesson>", mode)
    print(mode, type(tree).__name__, type(code).__name__)
for level in (0, 1, 2):
    code = compile('"""doc"""\nassert False\n', "<lesson>", "exec", optimize=level)
    print(level, code.co_consts)
```

**خروجی ثبت‌شده:**

```text
exec Module code
eval Expression code
single Interactive code
0 ('doc',)
1 ('doc', None)
2 (None,)
```

**تشریح:** هر mode ریشه AST متفاوتی دارد. optimize روی assert و docstring اثر دارد؛ بدون اجرای متن، فراداده را بررسی می‌کنیم.

**تمرین تکمیلی:** تلاش کنید x = 5 را در mode eval کامپایل کنید.

## 18. موقعیت توکن در برابر AST

[فایل اجرایی](18_unicode_positions.py)

```bash
python examples/18_unicode_positions.py
```

```python
import ast
import io
import tokenize

source = "نمره = 15\n"
number = next(t for t in tokenize.generate_tokens(io.StringIO(source).readline) if t.type == tokenize.NUMBER)
constant = ast.parse(source).body[0].value
print("Token character column:", number.start[1])
print("AST UTF-8 byte offset:", constant.col_offset)
```

**خروجی ثبت‌شده:**

```text
Token character column: 7
AST UTF-8 byte offset: 11
```

**تشریح:** ستون ابزار tokenize برحسب نویسه و AST برحسب بایت UTF-8 است؛ برای نام فارسی متفاوت می‌شود.

**تمرین تکمیلی:** نام فارسی را با score جایگزین و دو ستون را مقایسه کنید.
