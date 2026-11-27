# مثال‌های اجرایی جلسه ۰۳

[بازگشت به جزوه](../README.md)

همه مثال‌ها مستقل و بدون وابستگی خارجی‌اند. از پوشه جلسه اجرا کنید؛ خروجی‌های زیر در Python 3.13.5 ثبت شده‌اند. پیش از اجرا خروجی را پیش‌بینی کنید. مثال‌های مبتنی بر فرض ورودی معتبر را بدون تغییر قرارداد برای داده خارجی به کار نبرید.


## 01 — مدل ورودی، پردازش، خروجی

**مسئله:** تبدیل ۱۳۵ دقیقه نامنفی به ساعت و دقیقه.

[فایل Python](01_ipo.py)

```python
minutes = 135
hours = minutes // 60
remaining = minutes % 60
print(hours, remaining)
```

**خروجی ثبت‌شده:**

```text
2 15
```

**تشریح:** `//` خارج قسمت صحیح و `%` باقیمانده را می‌دهد. `hours` و `remaining` دو بخش خروجی‌اند. شرط بازسازی 60*hours+remaining=minutes است.

**فعالیت تکمیلی:** مقدار ۶۰ و صفر را جایگزین کنید؛ مقدار منفی خارج قرارداد است.


## 02 — تصمیم‌گیری و مرز قبولی

**مسئله:** طبقه‌بندی نمره صحیح از صفر تا ۲۰.

[فایل Python](02_selection.py)

```python
score = 10
if type(score) is not int or not 0 <= score <= 20:
    print("Invalid")
elif score >= 10:
    print("Pass")
else:
    print("Fail")
```

**خروجی ثبت‌شده:**

```text
Pass
```

**تشریح:** شرط اول داده نامعتبر را رد می‌کند. `or` یعنی یکی از شرایط کافی است؛ ارزیابی کوتاه‌مدار باعث می‌شود رشته نامعتبر مقایسه عددی نشود. `elif` فقط اگر شرط قبلی نادرست بوده بررسی می‌شود.

**فعالیت تکمیلی:** نمرات ۹، ۲۰، ۲۱ و رشته "10" را آزمایش کنید.


## 03 — تکرار و خاتمه

**مسئله:** شمارش معکوس از ۳ تا ۱.

[فایل Python](03_countdown.py)

```python
n = 3
while n > 0:
    print(n)
    n -= 1
print("Done")
```

**خروجی ثبت‌شده:**

```text
3
2
1
Done
```

**تشریح:** `while` قبل از هر دور شرط را بررسی می‌کند. `n -= 1` مقدار کاهنده است. در صفر شرط نادرست می‌شود و Done چاپ می‌شود.

**فعالیت تکمیلی:** n=0 و n=1 را بررسی کنید؛ حذف کاهش را فقط روی کاغذ تحلیل کنید.


## 04 — انباره و جدول ردگیری

**مسئله:** نمایش مجموع و تعداد بعد از هر گام.

[فایل Python](04_accumulator_trace.py)

```python
values = [4, 7, 2]
total = 0
count = 0
print("step value total count")
for value in values:
    total += value
    count += 1
    print(count, value, total, count)
print("total:", total)
```

**خروجی ثبت‌شده:**

```text
step value total count
1 4 4 1
2 7 11 2
3 2 13 3
total: 13
```

**تشریح:** لیست ترتیب دارد. `for` هر عضو را به value می‌دهد؛ total و count پیش از حلقه صفر هستند. چاپ داخل حلقه وضعیت پس از گام را نشان می‌دهد.

**فعالیت تکمیلی:** لیست تهی و [0, -2, 2] را امتحان کنید.


## 05 — بیشینه با مقداردهی درست

**مسئله:** پیدا کردن بیشینه لیست غیرتهی حتی با مقادیر منفی.

[فایل Python](05_maximum.py)

```python
def maximum(values):
    if not values:
        raise ValueError("empty list")
    best = values[0]
    for i in range(1, len(values)):
        if values[i] > best:
            best = values[i]
    return best

print(maximum([-8, -3, -9, -4]))
```

**خروجی ثبت‌شده:**

```text
-3
```

**تشریح:** `def` تابع می‌سازد؛ `not values` برای لیست تهی درست است. `raise` خطای صریح می‌دهد. اندیس صفر عضو اول و range(1,n) همه اعضای باقی‌مانده است. `return` نتیجه را بازمی‌گرداند.

**فعالیت تکمیلی:** لیست تک‌عضوی و همه مقادیر مساوی را امتحان کنید.


## 06 — شمارش مشروط

**مسئله:** تعداد نمرات قبول با فرض معتبر بودن همه نمرات.

[فایل Python](06_count_passed.py)

```python
scores = [9, 10, 20, 4, 10]
passed = 0
for score in scores:
    if score >= 10:
        passed += 1
failed = len(scores) - passed
print(passed, failed)
```

**خروجی ثبت‌شده:**

```text
3 2
```

**تشریح:** حلقه تمام نمره‌ها را می‌بیند؛ شمارنده فقط در شاخه قبولی افزایش می‌یابد. `len` تعداد اعضاست.

**فعالیت تکمیلی:** همه قبول، همه رد و لیست تهی را آزمایش کنید.


## 07 — تجزیه و تفکیک مسئولیت

**مسئله:** محاسبه قیمت کل و نمایش جداگانه؛ قیمت و تعداد صحیح نامنفی فرض شده‌اند.

[فایل Python](07_functions.py)

```python
def line_total(price, quantity):
    return price * quantity


def invoice_total(first, second):
    return first + second

subtotal = line_total(120, 3)
other = line_total(50, 2)
print(invoice_total(subtotal, other))
```

**خروجی ثبت‌شده:**

```text
460
```

**تشریح:** تابع اول هزینه یک ردیف را می‌دهد، تابع دوم جمع دو ردیف را. محاسبه از چاپ مستقل است؛ فراخوانی تابع نتیجه return را دریافت می‌کند.

**فعالیت تکمیلی:** ردیفی با تعداد صفر اضافه کنید؛ چگونه تابع جمع را برای تعداد دلخواه ردیف تغییر می‌دهید؟


## 08 — حلقه تو در تو

**مسئله:** شمارش و چاپ زوج‌های اندیسی بدون تکرار.

[فایل Python](08_pairs.py)

```python
n = 4
count = 0
for i in range(n):
    for j in range(i + 1, n):
        print(i, j)
        count += 1
print("pairs:", count)
```

**خروجی ثبت‌شده:**

```text
0 1
0 2
0 3
1 2
1 3
2 3
pairs: 6
```

**تشریح:** حلقه داخلی فقط اندیس‌های بزرگ‌تر از i را می‌گیرد. n=4 تعداد 6 زوج دارد و هیچ زوج معکوسی تکرار نمی‌شود.

**فعالیت تکمیلی:** n=0، 1، 5 را امتحان کنید و با فرمول مقایسه کنید.


## 09 — جست‌وجوی خطی

**مسئله:** بازگرداندن اولین اندیس هدف یا -1.

[فایل Python](09_linear_search.py)

```python
def linear_search(values, target):
    for i in range(len(values)):
        if values[i] == target:
            return i
    return -1

print(linear_search([8, 3, 5, 3], 3))
print(linear_search([8, 3, 5, 3], 7))
print(linear_search([], 3))
```

**خروجی ثبت‌شده:**

```text
1
-1
-1
```

**تشریح:** `range(len(values))` همه اندیس‌ها را می‌سازد. اولین `return` تابع را متوقف می‌کند. اگر حلقه تمام شود، -1 بازگردانده می‌شود.

**فعالیت تکمیلی:** هدف در اندیس صفر و آخر را آزمایش کنید؛ چرا -1 را نباید به عنوان اندیس واقعی استفاده کرد؟


## 10 — جست‌وجوی دودویی با ردگیری

**مسئله:** پیدا کردن هر رخداد هدف در لیست مرتب صعودی.

[فایل Python](10_binary_search.py)

```python
def binary_search(values, target):
    low, high = 0, len(values) - 1
    while low <= high:
        mid = low + (high - low) // 2
        print(low, high, mid, values[mid])
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

values = [2, 5, 8, 12, 16, 23, 38]
print("found:", binary_search(values, 23))
print("missing:", binary_search(values, 6))
```

**خروجی ثبت‌شده:**

```text
0 6 3 12
4 6 5 23
found: 5
0 6 3 12
0 2 1 5
2 2 2 8
missing: -1
```

**تشریح:** انتساب دو نام با کاما مقدار اولیه بازه را می‌دهد. mid اندیس وسط و نه مقدار وسط است. در هر دور، اندیس بررسی‌شده از بازه حذف می‌شود یا پاسخ بازمی‌گردد. مرتب بودن پیش‌شرط است و این تابع آن را بررسی نمی‌کند.

**فعالیت تکمیلی:** لیست تهی، تک‌عضوی، هدف کوچک‌تر از همه و بزرگ‌تر از همه را آزمایش کنید.


## 11 — الگوریتم اقلیدس

**مسئله:** محاسبه GCD برای ورودی‌های صحیح نامنفی.

[فایل Python](11_euclid.py)

```python
def gcd(a, b):
    while b != 0:
        r = a % b
        print(a, b, r)
        a = b
        b = r
    return a

print("gcd:", gcd(48, 18))
```

**خروجی ثبت‌شده:**

```text
48 18 12
18 12 6
12 6 0
gcd: 6
```

**تشریح:** تا وقتی b صفر نشده، باقیمانده را پیش از تغییر a ذخیره می‌کنیم. زوج جدید (b,r) همان gcd را دارد و b کاهش می‌یابد.

**فعالیت تکمیلی:** gcd(18,48)، gcd(0,5) و gcd(0,0) را بررسی کنید.


## 12 — بررسی ناوردا در زمان توسعه

**مسئله:** پایش ناوردای حلقه جمع برای ورودی کوچک.

[فایل Python](12_invariant.py)

```python
values = [4, 7, 2]
i = 0
total = 0
while i < len(values):
    assert total == sum(values[:i])
    total += values[i]
    i += 1
assert total == sum(values)
print(total)
```

**خروجی ثبت‌شده:**

```text
13
```

**تشریح:** `values[:i]` برش i عضو اول است؛ `sum` مجموع را می‌دهد. assert بررسی نمونه‌ای ناوردا است؛ اثبات نیست. این بررسی برش و جمع تکراری دارد و هزینه را بالا می‌برد، پس برای آموزش است.

**فعالیت تکمیلی:** عمداً در یک کپی محلی total را اشتباه افزایش دهید؛ assert باید در بررسی بعدی یا پایانی شکست بخورد.


## 13 — آزمون مرزی

**مسئله:** بررسی آستانه قبولی با تست‌های ساده.

[فایل Python](13_boundary_tests.py)

```python
def is_pass(score):
    if type(score) is not int or not 0 <= score <= 20:
        raise ValueError("invalid score")
    return score >= 10

for score, expected in [(0, False), (9, False), (10, True), (11, True), (20, True)]:
    actual = is_pass(score)
    assert actual == expected
    print(score, actual)
for invalid in [-1, 21, True, "10"]:
    try:
        is_pass(invalid)
    except ValueError:
        print("rejected:", repr(invalid))
    else:
        raise AssertionError("invalid value accepted")
```

**خروجی ثبت‌شده:**

```text
0 False
9 False
10 True
11 True
20 True
rejected: -1
rejected: 21
rejected: True
rejected: '10'
```

**تشریح:** زوج‌ها ورودی و نتیجه مورد انتظار هستند. `try/except` خطای مورد انتظار را می‌گیرد؛ else در نبود خطا اجرا می‌شود. repr نوع ظاهری رشته را مشخص می‌کند.

**فعالیت تکمیلی:** شرط >= را > کنید و ببینید کدام تست شکست می‌خورد. با -O اجرا نکنید؛ assert ممکن است حذف شود.


## 14 — مثال مخالف روش حریصانه

**مسئله:** نشان دادن عدم بهینگی انتخاب بزرگ‌ترین سکه.

[فایل Python](14_greedy_counterexample.py)

```python
remaining = 6
chosen = []
for coin in [4, 3, 1]:
    while remaining >= coin:
        chosen.append(coin)
        remaining -= coin
print("greedy:", chosen, len(chosen))
print("better:", [3, 3], 2)
```

**خروجی ثبت‌شده:**

```text
greedy: [4, 1, 1] 3
better: [3, 3] 2
```

**تشریح:** `append` عضو را به انتهای لیست اضافه می‌کند. تا زمانی که سکه جا شود انتخاب می‌شود. وجود سکه ۱ تضمین می‌کند در این مثال باقیمانده صفر شود، ولی تعداد سکه‌ها بهینه نیست.

**فعالیت تکمیلی:** مبلغ ۸ را آزمایش کنید. آیا مثال موفق می‌تواند بهینگی عمومی را اثبات کند؟


## 15 — شمارش عملیات و رشد

**مسئله:** مقایسه probe در بدترین حالت نمونه، هدف خارج از سمت راست.

[فایل Python](15_operation_counts.py)

```python
def binary_probes(n):
    low, high = 0, n - 1
    probes = 0
    # Sorted virtual list: values[i] == i; target == n.
    while low <= high:
        mid = (low + high) // 2
        probes += 1
        low = mid + 1
    return probes

print("n linear binary pairs")
for n in [0, 8, 16, 1024]:
    print(n, n, binary_probes(n), n * (n - 1) // 2)
```

**خروجی ثبت‌شده:**

```text
n linear binary pairs
0 0 0 0
8 8 4 28
16 16 5 120
1024 1024 11 523776
```

**تشریح:** داده مجازی 0 تا n-1 است؛ هدف n همیشه بزرگ‌تر است. بنابراین هر probe به نیمه راست می‌رود. شمارش زوج با فرمول است، نه اجرای حلقه زوج‌ها. عدد چاپی تعداد عملیات شاخص است نه زمان.

**فعالیت تکمیلی:** n=7 و 8 و 9 را مقایسه کنید؛ علت افزایش یک واحد در توان دو چیست؟


## 16 — مشاهده اجرای حلقه در CPython

**مسئله:** بررسی مقدماتی Bytecode؛ خروجی وابسته به نسخه است.

[فایل Python](16_execution_model.py)

```python
import dis


def total_of(values):
    total = 0
    for value in values:
        total += value
    return total

print("result:", total_of([1, 2, 3]))
dis.dis(total_of)
```

**خروجی ثبت‌شده:**

```text
result: 6
  5           RESUME                   0

  6           LOAD_CONST               1 (0)
              STORE_FAST               1 (total)

  7           LOAD_FAST                0 (values)
              GET_ITER
      L1:     FOR_ITER                 7 (to L2)
              STORE_FAST               2 (value)

  8           LOAD_FAST_LOAD_FAST     18 (total, value)
              BINARY_OP               13 (+=)
              STORE_FAST               1 (total)
              JUMP_BACKWARD            9 (to L1)

  7   L2:     END_FOR
              POP_TOP

  9           LOAD_FAST                1 (total)
              RETURN_VALUE
```

**تشریح:** `import` ماژول استاندارد را در دسترس می‌گذارد. dis نمایش دستورهای میانی تابع را چاپ می‌کند؛ در نسخه‌های CPython معمولاً عملیات پیمایش، جمع و پرش دیده می‌شود. جزئیات opcode قرارداد ثابت زبان نیست.

**فعالیت تکمیلی:** خروجی را با تغییر بدنه به sum(values) مقایسه کنید؛ اختلاف تعداد opcode الزاماً اختلاف زمان مشابه نیست.
