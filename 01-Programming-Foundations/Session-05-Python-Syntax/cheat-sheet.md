# Cheat Sheet — ساختار و اجرای برنامه

[جزوه](README.md)

| مفهوم | شکل / ابزار |
| --- | --- |
| نام معتبر | `name.isidentifier() and not keyword.iskeyword(name)` |
| کلیدواژه نرم | `keyword.issoftkeyword(name)` |
| Literal | `42`, `0x2a`, `'text'`, `b'ABC'` |
| نمایش ظرف | `[1, 2]`, `(1,)`, `{1, 2}`, `{'a': 1}` |
| انتساب | `total = price * quantity` |
| مقایسه | `a == b` |
| عبارت انتساب | `(n := 5)` |
| بلوک | `if condition:` سپس بدنه با تورفتگی سازگار |
| بدنه موقت خالی | `pass` |
| توضیح | `# reason` بیرون رشته |
| Docstring | رشته مستقل نخست در بدنه ماژول، کلاس یا تابع |
| ادامه خط ترجیحی | پرانتز، کروشه یا آکولاد باز |
| توکن‌ها | `tokenize.generate_tokens(io.StringIO(source).readline)` |
| AST | `ast.dump(ast.parse(source), indent=2)` |
| بررسی ساختاری | `compile(source, '<source>', 'exec', dont_inherit=True)` |
| Bytecode | `dis.dis(function)` |
| اطلاعات code | `function.__code__.co_varnames` |
| نقطه ورود | `if __name__ == '__main__': main()` |

```bash
python -m tokenize examples/06_indentation.py
python -m ast examples/06_indentation.py
python -m dis examples/06_indentation.py
python -m py_compile examples/06_indentation.py
python -m compileall -q examples
python mini-project/source_inspector.py examples/06_indentation.py --json
```

compile و py_compile کد هدف را اجرا نمی‌کنند. دو فرمان compileall و py_compile فایل cache می‌سازند. `-B` مانع نوشتن خودکار cache هنگام import است؛ `-O` و `-OO` می‌توانند assert و (در OO) Docstring را حذف کنند.

| نوع خطا | راه بررسی |
| --- | --- |
| SyntaxError / IndentationError / TabError | قواعد، colon، پرانتز و تورفتگی |
| NameError | تعریف، نام‌گذاری و ترتیب اجرا |
| TypeError | نوع داده و قرارداد عملگر/تابع |
| ValueError | معتبر بودن مقدار |
| خطای منطقی | Trace Table و تست مرزی |

**یادآوری:** AST موفق الزاماً compile موفق نیست؛ compile موفق الزاماً اجرای موفق نیست؛ اجرای موفق الزاماً پاسخ صحیح مسئله نیست. Bytecode جزئیات CPython است؛ خروجی dis به نسخه وابسته است. هیچ متن نامطمئن را با eval یا exec اجرا نکنید.
