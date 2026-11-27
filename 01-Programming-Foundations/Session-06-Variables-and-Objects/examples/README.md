# آزمایشگاه مثال‌های جلسه ششم

[جزوه](../README.md)

از پوشه جلسه دستورات را اجرا کنید. خروجی‌ها از CPython محلی ثبت شده‌اند؛ مقادیر حافظه و شمارش ارجاع قطعی نیستند. ابتدا پیش‌بینی، سپس اجرا و تحلیل کنید.

## 01. اتصال نام و اتصال مجدد

فایل: [01_binding.py](01_binding.py)

```bash
python examples/01_binding.py
```

```python
x = 10
y = x
x = 20
print(x, y)
```

**خروجی ثبت‌شده:**

```text
20 10
```

**تحلیل:** ابتدا دو نام به عدد ۱۰ اشاره می‌کنند. انتساب سوم فقط اتصال x را عوض می‌کند.

**فعالیت تکمیلی:** x را دوباره به y متصل کنید و خروجی را پیش‌بینی کنید.

## 02. هویت و برابری

فایل: [02_identity.py](02_identity.py)

```bash
python examples/02_identity.py
```

```python
a = [1, 2]
b = [1, 2]
c = a
print(a == b, a is b)
print(a is c, id(a) == id(c))
```

**خروجی ثبت‌شده:**

```text
True False
True True
```

**تحلیل:** هر literal لیست یک ظرف مستقل می‌سازد. c همان شیء a است؛ id دو نام در طول عمر شیء یکی است.

**فعالیت تکمیلی:** یک عضو b را تغییر دهید و سه مقایسه را تکرار کنید.

## 03. نوع پویا و زیرنوع

فایل: [03_types.py](03_types.py)

```bash
python examples/03_types.py
```

```python
value = 42
print(type(value).__name__)
value = "42"
print(type(value).__name__)
print(isinstance(True, int), type(True) is int)
try:
    print(value + 1)
except TypeError as exc:
    print(type(exc).__name__)
```

**خروجی ثبت‌شده:**

```text
int
str
True False
TypeError
```

**تحلیل:** نوع به شیء تعلق دارد؛ bool زیرنوع int است. جمع رشته و int مجاز نیست.

**فعالیت تکمیلی:** با int مقدار رشته را تبدیل و سپس جمع کنید.

## 04. انتساب چندگانه

فایل: [04_unpacking.py](04_unpacking.py)

```bash
python examples/04_unpacking.py
```

```python
x, y = 3, 8
x, y = y, x
print(x, y)
first, *middle, last = [1, 2, 3, 4]
print(first, middle, last)
try:
    a, b = [1]
except ValueError:
    print("wrong length")
```

**خروجی ثبت‌شده:**

```text
8 3
1 [2, 3] 4
wrong length
```

**تحلیل:** سمت راست پیش از اتصال چپ ارزیابی می‌شود؛ هدف ستاره‌دار باقیمانده را در list می‌گیرد.

**فعالیت تکمیلی:** حالت دو عنصر و سپس یک عنصر را امتحان کنید.

## 05. تغییر درجا و اتصال مجدد

فایل: [05_aliasing.py](05_aliasing.py)

```bash
python examples/05_aliasing.py
```

```python
a = [10, 20]
b = a
b.append(30)
print(a, b, a is b)
b = [99]
print(a, b, a is b)
```

**خروجی ثبت‌شده:**

```text
[10, 20, 30] [10, 20, 30] True
[10, 20, 30] [99] False
```

**تحلیل:** append شیء مشترک را تغییر می‌دهد؛ انتساب آخر فقط b را متصل می‌کند.

**فعالیت تکمیلی:** به جای انتساب آخر از b.clear استفاده کنید.

## 06. عملگر انتساب افزوده

فایل: [06_augmented.py](06_augmented.py)

```bash
python examples/06_augmented.py
```

```python
a = [1]
b = a
a += [2]
print(a, b, a is b)
a = a + [3]
print(a, b, a is b)
x = y = 1
x += 1
print(x, y)
```

**خروجی ثبت‌شده:**

```text
[1, 2] [1, 2] True
[1, 2, 3] [1, 2] False
2 1
```

**تحلیل:** برای list، += درجا و + ظرف تازه می‌سازد؛ int تغییرناپذیر است.

**فعالیت تکمیلی:** ترتیب + و += را برعکس کنید و نتیجه را تحلیل کنید.

## 07. تاپل و اعضای mutable

فایل: [07_immutable_container.py](07_immutable_container.py)

```bash
python examples/07_immutable_container.py
```

```python
t = ([1],)
try:
    t[0] += [2]
except TypeError:
    print("assignment failed")
print(t)
try:
    hash(t)
except TypeError:
    print("not hashable")
```

**خروجی ثبت‌شده:**

```text
assignment failed
([1, 2],)
not hashable
```

**تحلیل:** لیست تغییر می‌کند و انتساب مجدد عضو تاپل خطا می‌دهد. تاپل دارای لیست hashable نیست.

**فعالیت تکمیلی:** با t[0].extend([3]) تغییر عمدی را بدون خطا انجام دهید.

## 08. ساخت ماتریس مستقل

فایل: [08_matrix.py](08_matrix.py)

```bash
python examples/08_matrix.py
```

```python
bad = [[0] * 3] * 2
bad[0][0] = 7
print(bad, bad[0] is bad[1])
good = [[0] * 3 for _ in range(2)]
good[0][0] = 7
print(good, good[0] is good[1])
```

**خروجی ثبت‌شده:**

```text
[[7, 0, 0], [7, 0, 0]] True
[[7, 0, 0], [0, 0, 0]] False
```

**تحلیل:** ضرب بیرونی ارجاع سطر را تکرار می‌کند؛ comprehension در هر تکرار سطر تازه می‌سازد.

**فعالیت تکمیلی:** ماتریس ۳ در ۴ بسازید و فقط سطر سوم را تغییر دهید.

## 09. کپی سطحی و عمیق

فایل: [09_copy_depth.py](09_copy_depth.py)

```bash
python examples/09_copy_depth.py
```

```python
from copy import copy, deepcopy
original = [[1, 2], [3]]
shallow = copy(original)
deep = deepcopy(original)
original[0].append(9)
print(original, shallow, deep)
print(original is shallow, original[0] is shallow[0])
```

**خروجی ثبت‌شده:**

```text
[[1, 2, 9], [3]] [[1, 2, 9], [3]] [[1, 2], [3]]
False True
```

**تحلیل:** ظرف سطحی جدا ولی عضو داخلی مشترک است؛ deep برای این داده مستقل است.

**فعالیت تکمیلی:** به shallow یک سطر بیرونی اضافه کنید؛ آیا original تغییر می‌کند؟

## 10. اشتراک و چرخه در deepcopy

فایل: [10_copy_graph.py](10_copy_graph.py)

```bash
python examples/10_copy_graph.py
```

```python
from copy import deepcopy
shared = []
source = [shared, shared]
clone = deepcopy(source)
print(clone[0] is clone[1], clone[0] is shared)
cycle = []
cycle.append(cycle)
new = deepcopy(cycle)
print(new[0] is new, new is cycle)
```

**خروجی ثبت‌شده:**

```text
True False
True False
```

**تحلیل:** memo چرخه و اشتراک داخلی را حفظ می‌کند.

**فعالیت تکمیلی:** یک چرخه دیکشنری بسازید و ارتباط کپی را با is بررسی کنید.

## 11. پارامتر تابع و مالکیت

فایل: [11_call_sharing.py](11_call_sharing.py)

```bash
python examples/11_call_sharing.py
```

```python
def change(items):
    items.append(5)
    items = [99]
    return items

source = [1]
result = change(source)
print(source, result)
```

**خروجی ثبت‌شده:**

```text
[1, 5] [99]
```

**تحلیل:** اتصال پارامتر محلی است؛ تغییر شیء مشترک از بیرون قابل مشاهده است.

**فعالیت تکمیلی:** تابع را طوری تغییر دهید که source دست‌نخورده بماند.

## 12. محدوده نام و nonlocal

فایل: [12_scope.py](12_scope.py)

```bash
python examples/12_scope.py
```

```python
label = "global"
def outer():
    label = "enclosing"
    def inner():
        nonlocal label
        label = "changed"
    inner()
    return label

print(outer(), label)
def broken():
    print(label)
    label = "local"

try:
    broken()
except UnboundLocalError:
    print("local before binding")
```

**خروجی ثبت‌شده:**

```text
changed global
local before binding
```

**تحلیل:** nonlocal اتصال بیرونی تابع را تغییر می‌دهد؛ وجود انتساب در broken نام را محلی می‌کند.

**فعالیت تکمیلی:** پارامتر و return را به جای nonlocal امتحان کنید.

## 13. حذف اتصال نام

فایل: [13_del_name.py](13_del_name.py)

```bash
python examples/13_del_name.py
```

```python
a = [1, 2]
b = a
del a
print(b)
try:
    print(a)
except NameError:
    print("name removed")
del b[0]
print(b)
```

**خروجی ثبت‌شده:**

```text
[1, 2]
name removed
[2]
```

**تحلیل:** del a نام را حذف می‌کند ولی del b[0] عضو ظرف را حذف می‌کند.

**فعالیت تکمیلی:** قبل از حذف عضو یک alias دیگر تعریف کنید.

## 14. شمارش ارجاع CPython

فایل: [14_refcount.py](14_refcount.py)

```bash
python examples/14_refcount.py
```

```python
import sys
if sys.implementation.name == "cpython":
    obj = []
    print(sys.getrefcount(obj))
    alias = obj
    print(sys.getrefcount(obj))
    del alias
    print(sys.getrefcount(obj))
else:
    print("CPython-only observation")
```

**خروجی ثبت‌شده:**

```text
2
3
2
```

**تحلیل:** تعداد مشاهده‌شده به build و محیط وابسته است؛ خود تابع ممکن است ارجاع موقت بسازد.

**فعالیت تکمیلی:** یک ظرف شامل obj بسازید و شمارنده را مشاهده کنید.

## 15. چرخه و weakref

فایل: [15_gc_cycle.py](15_gc_cycle.py)

```bash
python examples/15_gc_cycle.py
```

```python
import gc
import weakref

class Node:
    pass

node = Node()
node.link = node
observer = weakref.ref(node)
del node
gc.collect()
print("collected:", observer() is None)
```

**خروجی ثبت‌شده:**

```text
collected: True
```

**تحلیل:** weakref مالک قوی نیست؛ GC چرخه غیرقابل دسترسی را می‌تواند جمع کند.

**فعالیت تکمیلی:** نام دیگری برای node نگه دارید و مشاهده کنید چرا زنده می‌ماند.

## 16. کش عدد و interning

فایل: [16_cache_intern.py](16_cache_intern.py)

```bash
python examples/16_cache_intern.py
```

```python
import sys
for text in ("42", "1000"):
    a, b = int(text), int(text)
    print(text, a == b, a is b)
x = sys.intern("".join(["data", "_model"]))
y = sys.intern("".join(["data_", "model"]))
print(x == y, x is y)
```

**خروجی ثبت‌شده:**

```text
42 True True
1000 True False
True True
```

**تحلیل:** هویت اعداد مشاهده پیاده‌سازی است. خروجی intern را نگه می‌داریم.

**فعالیت تکمیلی:** با رشته‌های ساخته‌شده در زمان اجرا بدون intern آزمایش کنید؛ فقط به == اعتماد کنید.

## 17. annotation و اعتبارسنجی

فایل: [17_annotations.py](17_annotations.py)

```bash
python examples/17_annotations.py
```

```python
quantity: int = 3
quantity = "three"
print(type(quantity).__name__)
def validate(value: int) -> int:
    if type(value) is not int:
        raise TypeError("expected int")
    return value

for item in (5, True, "5"):
    try:
        print(validate(item))
    except TypeError:
        print("invalid type")
```

**خروجی ثبت‌شده:**

```text
str
5
invalid type
invalid type
```

**تحلیل:** annotation مانع انتساب نیست؛ اعتبارسنجی صریح قرارداد عدد صحیح را اعمال می‌کند.

**فعالیت تکمیلی:** اگر bool مجاز باشد isinstance را امتحان کنید.

## 18. ارزیابی annotation در نسخه‌های مختلف

فایل: [18_deferred_annotations.py](18_deferred_annotations.py)

```bash
python examples/18_deferred_annotations.py
```

```python
import sys
source = "def f(value: Later) -> Later:\n    return value\n"
namespace = {}
try:
    exec(compile(source, "<trusted demo>", "exec"), namespace)
except NameError:
    print("eager evaluation at definition")
else:
    print("definition succeeded")
    namespace["Later"] = int
    print(namespace["f"].__annotations__)
print("Python:", sys.version_info[:2])
```

**خروجی ثبت‌شده:**

```text
eager evaluation at definition
Python: (3, 13)
```

**تحلیل:** کد ثابت و قابل اعتماد آزمایش می‌شود؛ در 3.14 انتظار می‌رود تعریف پیش از Later موفق و پس از اتصال Later، annotation قابل خواندن باشد. شاخه جدید نیازمند 3.14 است.

**فعالیت تکمیلی:** با تعریف Later پیش از تابع، هر دو نسخه را مقایسه کنید. هرگز ورودی ناشناس را exec نکنید.

## 19. پیش‌فرض mutable

فایل: [19_default_argument.py](19_default_argument.py)

```bash
python examples/19_default_argument.py
```

```python
def bad(value, items=[]):
    items.append(value)
    return items

def good(value, items=None):
    if items is None:
        items = []
    items.append(value)
    return items

print(bad(1))
print(bad(2))
print(good(1), good(2))
```

**خروجی ثبت‌شده:**

```text
[1]
[1, 2]
[1] [2]
```

**تحلیل:** پیش‌فرض bad یک بار ساخته می‌شود؛ good برای None ظرف جدید می‌سازد.

**فعالیت تکمیلی:** یک لیست صریح به good بدهید و بررسی کنید آیا تغییر می‌کند.

## 20. اندازه مستقیم و گراف

فایل: [20_size.py](20_size.py)

```bash
python examples/20_size.py
```

```python
import sys
shared = list(range(100))
outer = [shared, shared]
print("outer bytes:", sys.getsizeof(outer))
print("inner bytes:", sys.getsizeof(shared))
print("shared:", outer[0] is outer[1])
```

**خروجی ثبت‌شده:**

```text
outer bytes: 72
inner bytes: 856
shared: True
```

**تحلیل:** اندازه مستقیم شامل کل گراف نیست و سطر مشترک نباید دوبار شمرده شود. اندازه به build وابسته است.

**فعالیت تکمیلی:** طول shared را تغییر دهید و اندازه مستقیم دو ظرف را مقایسه کنید.
