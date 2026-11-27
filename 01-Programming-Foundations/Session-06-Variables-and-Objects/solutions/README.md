# پاسخ تشریحی تمرین‌های جلسه ششم

[تمرین‌ها](../exercises/README.md) · [جزوه](../README.md)

راه‌حل‌ها نمونه‌اند؛ معیار اصلی درک مدل ارجاع و قرارداد است. خروجی‌های اجرا روی CPython محلی ثبت شده‌اند.

## مقدماتی

### پاسخ 01 — ردگیری اتصال عدد

ابتدا a به O1=7، سپس b به O1 متصل است. گام سوم a به O2=8 وصل می‌شود و b در O1 می‌ماند. عدد ۷ تغییر نمی‌کند.

```python
a = 7
b = a
a = 8
assert (a, b) == (8, 7)
print(a, b)
```

خروجی ثبت‌شده:

```text
8 7
```

### پاسخ 02 — هویت در برابر برابری

دو literal لیست ظرف مستقل‌اند و محتوا برابر است. c تنها alias است. پاسخ True، False، True است.

```python
a = [2]
b = [2]
c = a
assert a == b and a is not b and a is c
print(a == b, a is b, a is c)
```

خروجی ثبت‌شده:

```text
True False True
```

### پاسخ 03 — نوع پویا

نوع به شیء تعلق دارد. اتصال نام عوض می‌شود؛ عمل جمع برای ترکیب str و int تعریف نشده است. تبدیل صریح بسته به هدف لازم است.

```python
x = 4
old = x
x = "4"
assert type(old) is int and type(x) is str
print(int(x) + 1)
```

خروجی ثبت‌شده:

```text
5
```

### پاسخ 04 — جدول mutability

int، tuple، str و bytes تغییرناپذیرند؛ list و dict تغییرپذیرند. تاپل اجازه تغییر ارجاع مستقیم ندارد ولی عضو list می‌تواند تغییر کند.

```python
t = ([1],)
t[0].append(2)
assert t == ([1, 2],)
print(t)
```

خروجی ثبت‌شده:

```text
([1, 2],)
```

### پاسخ 05 — swap و unpacking

سمت راست قبل از اتصال اهداف ارزیابی می‌شود. هدف ستاره‌دار لیست باقیمانده را می‌گیرد.

```python
a, b = 4, 9
a, b = b, a
first, *middle, last = [1, 2, 3, 4, 5]
assert (a, b, first, middle, last) == (9, 4, 1, [2, 3, 4], 5)
print(a, b, first, middle, last)
```

خروجی ثبت‌شده:

```text
9 4 1 [2, 3, 4] 5
```

## متوسط

### پاسخ 06 — سه گام aliasing

پس از اتصال b هر دو O1 هستند. پس از append هر دو [1,2] را می‌بینند. گام آخر b=O2=[3] و a=O1=[1,2] است.

```python
a = [1]
b = a
b.append(2)
assert a is b and a == [1, 2]
b = [3]
assert a == [1, 2] and b == [3] and a is not b
print(a, b)
```

خروجی ثبت‌شده:

```text
[1, 2] [3]
```

### پاسخ 07 — ماتریس مستقل

ضرب بیرونی ارجاع سطر را تکرار می‌کند. ساخت سطر در هر iteration تضمین می‌کند تغییر فقط همان سطر را تحت تأثیر قرار دهد.

```python
matrix = [[0] * 2 for _ in range(3)]
matrix[1][0] = 9
assert matrix == [[0, 0], [9, 0], [0, 0]]
print(matrix)
```

خروجی ثبت‌شده:

```text
[[0, 0], [9, 0], [0, 0]]
```

### پاسخ 08 — کپی انتخابی

کپی بیرونی سپس کپی سطحی لیست نمرات کافی است زیرا اعضای آن int هستند. تماس همان شیء می‌ماند. قرارداد را با is و mutation آزمون کنید.

```python
p = {"name": "Ali", "grades": [15], "contact": {"city": "Tehran"}}
q = p.copy()
q["grades"] = p["grades"].copy()
q["grades"].append(20)
assert p["grades"] == [15] and p["contact"] is q["contact"]
print(q)
```

خروجی ثبت‌شده:

```text
{'name': 'Ali', 'grades': [15, 20], 'contact': {'city': 'Tehran'}}
```

### پاسخ 09 — تفاوت += و +

+= در list درجا عمل می‌کند. + نتیجه تازه می‌سازد. y پس از اولین عمل [1,2] و پس از دوم همچنان [1,2] است.

```python
x = [1]
y = x
x += [2]
assert x is y
x = x + [3]
assert x is not y and y == [1, 2]
print(x, y)
```

خروجی ثبت‌شده:

```text
[1, 2, 3] [1, 2]
```

### پاسخ 10 — قرارداد تابع بدون تغییر ورودی

برای ظرف تخت اعداد، shallow copy کافی است. append روی ظرف جدید انجام می‌شود. تست باید هم محتوا و هم استقلال ظرف را بسنجد.

```python
def append_new(values, item):
    result = values.copy()
    result.append(item)
    return result

a = [1]
b = append_new(a, 2)
assert a == [1] and b == [1, 2] and a is not b
print(b)
```

خروجی ثبت‌شده:

```text
[1, 2]
```

## پیشرفته

### پاسخ 11 — deepcopy و اشتراک داخلی

memo یک نسخه برای هویت مشترک می‌سازد؛ دو عضو کپی به همان شیء تازه اشاره دارند. چرخه نیز در نسخه جدید به خودش متصل است.

```python
from copy import deepcopy
s = []
a = [s, s]
b = deepcopy(a)
assert b[0] is b[1] and b[0] is not s
a.append(a)
c = deepcopy(a)
assert c[-1] is c
print("graph preserved")
```

خروجی ثبت‌شده:

```text
graph preserved
```

### پاسخ 12 — تحلیل scope

کامپایلر x را در بلوک تابع محلی تشخیص می‌دهد. خواندن قبل از اتصال خطاست. پارامتر ورودی و return قرارداد روشن‌تری دارند.

```python
def change(x):
    print(x)
    return 6

x = 5
x = change(x)
assert x == 6
print(x)
```

خروجی ثبت‌شده:

```text
5
6
```

### پاسخ 13 — نوع دقیق و annotation

annotation کنترل زمان اجرا ندارد. ابتدا type دقیق و سپس بازه را بررسی می‌کنیم. bool زیرنوع int است اما در قرارداد نمره رد می‌شود.

```python
def validate_grade(value: int) -> int:
    if type(value) is not int:
        raise TypeError("integer required")
    if not 0 <= value <= 20:
        raise ValueError("out of range")
    return value

assert validate_grade(0) == 0 and validate_grade(20) == 20
for v in (True, 21, "5"):
    try:
        validate_grade(v)
    except (TypeError, ValueError) as exc:
        print(type(exc).__name__)
    else:
        raise AssertionError("invalid accepted")
```

خروجی ثبت‌شده:

```text
TypeError
ValueError
TypeError
```

### پاسخ 14 — گراف دسترسی و GC

قبل از حذف root چرخه قابل دسترسی و زنده است. بعد از حذف آخرین ریشه، چرخه غیرقابل دسترسی است و GC می‌تواند آن را جمع کند؛ زمان دقیق تضمین زبان نیست.

```python
import gc
import weakref
class Node:
    pass

a, b = Node(), Node()
a.link, b.link = b, a
w = weakref.ref(a)
del b
gc.collect()
assert w() is a
del a
gc.collect()
print(w() is None)
```

خروجی ثبت‌شده:

```text
True
```

### پاسخ 15 — هزینه کپی

اتصال نام مستقل از طول است: O(1) در مدل ساده، با صرف‌نظر از هزینه نابودی شیء قبلی. shallow برای لیست n عضوی Θ(n) زمان و فضای ارجاع جدید دارد؛ deep برای گراف متعارف متناسب با گره‌ها و یال‌هاست (تقریب O(m+k) برای ساختار بدون چرخه و با اتم‌های ساده). نتیجه برای انواع سفارشی یا مقادیر بزرگ لزوماً همین نیست.

## اشکال‌زدایی

### پاسخ 16 — رفع پیش‌فرض mutable

پیش‌فرض در زمان تعریف ساخته می‌شود. None sentinel و ساخت list در بدنه مشکل را رفع می‌کند. اگر لیست صریح داده شود قرارداد این تابع تغییر آن است.

```python
def add(x, a=None):
    if a is None:
        a = []
    a.append(x)
    return a

first, second = add(1), add(2)
assert first == [1] and second == [2] and first is not second
print(first, second)
```

خروجی ثبت‌شده:

```text
[1] [2]
```

### پاسخ 17 — رفع مقایسه هویت

is وابسته به هویت است؛ کش و ادغام ثابت‌ها ممکن است رفتار را عوض کنند. == مقایسه عددی موردنظر را انجام می‌دهد.

```python
a, b = int("1000"), int("1000")
assert a == b
print(a == b)
```

خروجی ثبت‌شده:

```text
True
```

### پاسخ 18 — رفع خطای append

append درجا عمل می‌کند و None برمی‌گرداند؛ b[0] TypeError است. ابتدا ظرف تازه بسازید و سپس append را جدا انجام دهید.

```python
a = [1]
b = a.copy()
b.append(2)
assert a == [1] and b == [1, 2]
print(b[0])
```

خروجی ثبت‌شده:

```text
1
```

## چالشی

### پاسخ 19 — چالش انتساب جزئی و تاپل

ابتدا __iadd__ لیست را تغییر می‌دهد؛ سپس انتساب نتیجه به عضو تاپل مجاز نیست. خطا تراکنش نیست. برای تغییر عمدی فقط extend کنید.

```python
t = ([1],)
try:
    t[0] += [2]
except TypeError:
    pass
assert t == ([1, 2],)
t[0].extend([3])
assert t == ([1, 2, 3],)
print(t)
```

خروجی ثبت‌شده:

```text
([1, 2, 3],)
```

### پاسخ 20 — چالش طراحی snapshot

deepcopy برای گراف متعارف از memo استفاده می‌کند؛ اشتراک درونی حفظ می‌شود اما ظرف‌های mutable کپی مستقل‌اند. برای منابع خارجی، کلاس‌های سفارشی و اشیای ناشناس تضمین کلی نیست.

```python
from copy import deepcopy
shared = [10]
a = [shared, shared]
b = deepcopy(a)
assert a == b and b[0] is b[1] and b[0] is not a[0]
b[0].append(20)
assert a == [[10], [10]] and b == [[10, 20], [10, 20]]
print(a, b)
```

خروجی ثبت‌شده:

```text
[[10], [10]] [[10, 20], [10, 20]]
```
