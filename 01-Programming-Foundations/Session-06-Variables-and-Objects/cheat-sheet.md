# Cheat Sheet — Variables & Objects

[جزوه](README.md)

| دستور | معنی | نکته |
|---|---|---|
| `a = b` | اتصال نام a به شیء b | کپی نیست |
| `a, b = b, a` | جابه‌جایی | ابتدا راست ارزیابی می‌شود |
| `a, *rest = values` | unpacking | rest یک list است |
| `a is b` | هویت | برای None و sentinel مناسب |
| `a == b` | برابری | رفتار وابسته به نوع |
| `id(a)` | شناسه در طول عمر | شناسه دائمی نیست |
| `type(a)` | نوع واقعی | `type(True) is int` نادرست |
| `isinstance(a, int)` | نوع و زیرنوع | bool نیز پذیرفته می‌شود |
| `a.append(x)` | تغییر list | بازگشت None |
| `a += [x]` | افزایش list درجا | نوع‌های دیگر ممکن است متفاوت باشند |
| `a + [x]` | لیست بیرونی تازه | عناصر داخلی ممکن است مشترک باشند |
| `a.copy()` | کپی سطحی list/dict | عضو تو در تو مشترک |
| `copy.deepcopy(a)` | کپی گراف متعارف | memo، استثناهای نوع سفارشی |
| `del a` | حذف نام | شیء لزوماً نابود نمی‌شود |
| `del a[0]` | حذف عضو | ظرف تغییر می‌کند |
| `x: int = 3` | annotation | اعتبارسنجی خودکار نیست |
| `global x` | اتصال در ماژول | برای mutation معمولاً نیاز نیست |
| `nonlocal x` | اتصال در تابع بیرونی | نام موجود لازم است |
| `sys.getrefcount(a)` | مشاهده شمارنده CPython | مقدار قطعی تعداد نام‌ها نیست |
| `gc.collect()` | درخواست جمع‌آوری | خروجی تعداد بایت نیست |
| `sys.intern(s)` | interning رشته | نتیجه را نگه دارید |
| `sys.getsizeof(a)` | اندازه مستقیم | کل گراف نیست |

## الگوهای ایمن

```python
from copy import deepcopy

original = {"grades": [10, 20]}
independent = deepcopy(original)
independent["grades"].append(15)
assert original["grades"] == [10, 20]
```

```python
def append_item(value, items=None):
    if items is None:
        items = []
    items.append(value)
    return items
```

مقایسه عدد و متن با ==؛ بررسی نبود مقدار با is None. برای ماتریس مستقل `[[0] * cols for _ in range(rows)]`. برای اشیای قابل اعتماد از copy مناسب استفاده کنید و استقلال را با تغییر دوطرفه تست کنید. در 3.14 annotationهای deferred را در نظر بگیرید؛ GC و cache جزئیات پیاده‌سازی و نسخه‌اند.
