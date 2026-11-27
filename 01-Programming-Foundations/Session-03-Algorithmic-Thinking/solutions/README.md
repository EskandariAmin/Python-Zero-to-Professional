# پاسخ تشریحی ۲۰ تمرین جلسه سوم

[بازگشت](../README.md) · [تمرین‌ها](../exercises/README.md)

راه‌حل‌ها یکتا نیستند؛ معیار اصلی قرارداد و استدلال صحیح است. بلوک‌های کد مستقل هستند. تست‌های assert برای محیط آموزشی بدون `-O` اجرا می‌شوند.


## مقدماتی


### پاسخ 01 — صورت‌بندی تبدیل زمان

ورودی عدد صحیح نامنفی؛ خروجی سه عدد صحیح با ساعت نامنفی و دقیقه و ثانیه بین ۰ تا ۵۹. منفی رد شود. ابتدا ساعت کامل و سپس باقیمانده را حساب می‌کنیم. برای 3665 خروجی (1,1,5)، برای صفر (0,0,0). بازسازی `3600*h+60*m+s` باید برابر ورودی باشد.

```python
def split_seconds(n):
    if type(n) is not int or n < 0:
        raise ValueError("invalid duration")
    h, rest = divmod(n, 3600)
    m, sec = divmod(rest, 60)
    return h, m, sec

assert split_seconds(3665) == (1, 1, 5)
assert split_seconds(0) == (0, 0, 0)
```

معیار پذیرش: assertها بدون خطا اجرا شوند.


### پاسخ 02 — تجزیه و انتزاع

چهار زیرمسئله: اعتبارسنجی ردیف‌ها، محاسبه مبلغ هر ردیف، جمع مبالغ، نمایش فاکتور. داده ضروری برای محاسبه قیمت و تعداد است؛ شناسه یا نام برای نمایش نیز مهم است. رنگ لباس مشتری و مدل نمایشگر صندوق در این قرارداد بی‌ربط‌اند. اگر تخفیف یا مالیات اضافه شود قرارداد و داده لازم تغییر می‌کند. نمونه قیمت ۱۲۰ و تعداد ۳، قیمت ۵۰ و تعداد ۲، جمع ۴۶۰.


### پاسخ 03 — شبه‌کد زوج یا فرد

عدد زوج بر ۲ بخش‌پذیر است؛ شرط `n MOD 2 = 0` کافی است. خروجی به ترتیب Odd, Even, Even. باقیمانده Python برای مقسوم‌علیه مثبت در این مورد صفر یا یک است.

```text
IF n MOD 2 = 0
    RETURN Even
ELSE
    RETURN Odd
```

```python
def parity(n):
    if n % 2 == 0:
        return "Even"
    return "Odd"

assert [parity(n) for n in [-3, 0, 4]] == ["Odd", "Even", "Even"]
```

معیار پذیرش: assertها بدون خطا اجرا شوند.


### پاسخ 04 — فلوچارت هزینه ارسال

ابتدا نوع و دامنه بررسی می‌شود. اگر نامعتبر باشد Invalid؛ سپس اگر مبلغ حداقل 500 باشد صفر، وگرنه 30. خروجی‌ها 30،0 و Invalid هستند. فلوچارت در ادامه آمده است.

```mermaid
flowchart TD
    A([Start]) --> B{Valid amount?}
    B -->|No| C[/Invalid/]
    B -->|Yes| D{Amount at least 500?}
    D -->|Yes| E[/Return 0/]
    D -->|No| F[/Return 30/]
    C --> G([End])
    E --> G
    F --> G
```


### پاسخ 05 — جدول ردگیری جمع

انباره با صفر شروع می‌شود. مقادیر بعد از گام‌ها 3،1،6،6 است. خروجی 6. لیست تهی هیچ دوری ندارد و مجموع صفر است. جدول در ادامه آمده است.

| x | total قبل | total بعد |
|---:|---:|---:|
| 3 | 0 | 3 |
| -2 | 3 | 1 |
| 5 | 1 | 6 |
| 0 | 6 | 6 |


## متوسط


### پاسخ 06 — کمینه بدون min

مقدار اولیه عضو اول؛ سپس هر عضو باقی‌مانده را مقایسه کنید. ناوردا: best کوچک‌ترین عضو بخش دیده‌شده است. زمان خطی و حافظه اضافی ثابت. جواب‌ها ۳ و ۹.

```python
def minimum(values):
    if not values:
        raise ValueError("empty list")
    best = values[0]
    for i in range(1, len(values)):
        if values[i] < best:
            best = values[i]
    return best

assert minimum([8, 3, 5, 3]) == 3
assert minimum([9]) == 9
```

معیار پذیرش: assertها بدون خطا اجرا شوند.


### پاسخ 07 — شمارش و میانگین نمرات قبول

فقط وقتی score>=10 شمارنده و انباره را تغییر دهید. سه نمره قبول 10،20،15 هستند: مجموع 45، میانگین 15. در نبود قبول، None از تقسیم بر صفر جلوگیری می‌کند و با میانگین واقعی صفر متفاوت است.

```python
def passed_stats(scores):
    count = total = 0
    for score in scores:
        if score >= 10:
            count += 1
            total += score
    return count, total, total / count if count else None

assert passed_stats([9, 10, 20, 4, 15]) == (3, 45, 15)
assert passed_stats([0, 9]) == (0, 0, None)
```

معیار پذیرش: assertها بدون خطا اجرا شوند.


### پاسخ 08 — اولین و آخرین رخداد

first و last ابتدا -1؛ هر بار تطابق دیدیم last را به‌روز می‌کنیم و فقط اگر first هنوز -1 است آن را تغییر می‌دهیم. خروجی (1,4). در زمان خطی و حافظه ثابت، ترتیب اندیس‌ها حفظ می‌شود.

```python
def first_last(values, target):
    first = last = -1
    for i in range(len(values)):
        if values[i] == target:
            if first == -1:
                first = i
            last = i
    return first, last

assert first_last([4, 7, 7, 2, 7], 7) == (1, 4)
assert first_last([], 7) == (-1, -1)
```

معیار پذیرش: assertها بدون خطا اجرا شوند.


### پاسخ 09 — ردگیری دودویی

برای هدف ۱۳ ابتدا mid=2 مقدار ۶، low=3؛ سپس mid=4 مقدار ۱۳، return 4. برای هدف ۲ ابتدا high=1، سپس mid=0 مقدار ۱، low=1، سپس mid=1 مقدار ۴، high=0؛ بازه تهی و -1. جدول‌ها در ادامه آمده‌اند.

| target | low | high | mid | value | action |
|---:|---:|---:|---:|---:|---|
| 13 | 0 | 5 | 2 | 6 | low=3 |
| 13 | 3 | 5 | 4 | 13 | return 4 |
| 2 | 0 | 5 | 2 | 6 | high=1 |
| 2 | 0 | 1 | 0 | 1 | low=1 |
| 2 | 1 | 1 | 1 | 4 | high=0 |
| 2 | 1 | 0 | — | — | return -1 |


### پاسخ 10 — اقلیدس و خاتمه

84 MOD 30=24؛ 30 MOD 24=6؛ 24 MOD 6=0؛ جواب 6. در هر دور با b>0، باقیمانده از صفر تا b-1 است، پس b عدد صحیح نامنفی و اکیداً کاهنده است. رابطه مقسوم‌علیه مشترک ناورداست.


## پیشرفته


### پاسخ 11 — اثبات جمع اعداد ۱ تا n

در ابتدای شرط حلقه، i بین ۱ و n+1 و total مجموع ۱ تا i-1 است. مقداردهی i=1,total=0 درست است؛ افزودن i و افزایش آن گزاره را حفظ می‌کند. پایان i=n+1 است، پس مجموع کامل. تابع کاهنده n-i+1 در گام‌های فعال نامنفی است. زمان Θ(n)، فضای اضافی ثابت در مدل واحد هزینه. فرمول n(n+1)/2 جایگزین محاسباتی است.

```python
def sum_to(n):
    i, total = 1, 0
    while i <= n:
        total += i
        i += 1
    return total

assert sum_to(4) == 10
assert sum_to(0) == 0
```

معیار پذیرش: assertها بدون خطا اجرا شوند.


### پاسخ 12 — تحلیل تعداد زوج

برای هر i، تعداد j برابر n-i-1 است. جمع 0 تا n-1 برابر n(n-1)/2 است. برای 5 برابر 10 و برای 1000 برابر 499500. حلقه Θ(n²)، حافظه اضافی ثابت در مدل واحد هزینه؛ ذخیره همه زوج‌ها Θ(n²) فضای خروجی می‌خواهد.


### پاسخ 13 — نخستین رخداد در داده مرتب

از بازه نیمه‌باز [low,high) استفاده می‌کنیم. هدف یافتن نخستین اندیس با مقدار حداقل target است. اگر mid کوچک‌تر باشد، low=mid+1؛ وگرنه high=mid. ناوردا: همه اندیس‌های کمتر از low کوچک‌تر از target و همه اندیس‌های حداقل high دارای مقدار حداقل target هستند. طول high-low کاهش می‌یابد. پایان low=high؛ اگر مقدار دقیقاً برابر باشد همان اولین رخداد است. زمان Θ(log n) در بدترین حالت.

```python
def first_binary(values, target):
    low, high = 0, len(values)
    while low < high:
        mid = (low + high) // 2
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid
    if low < len(values) and values[low] == target:
        return low
    return -1

assert first_binary([1, 2, 2, 2, 5], 2) == 1
assert first_binary([1, 2, 2, 2, 5], 3) == -1
assert first_binary([], 2) == -1
```

معیار پذیرش: assertها بدون خطا اجرا شوند.


### پاسخ 14 — مقایسه دو الگوریتم تشخیص تکرار

روش زوج‌ها در بدترین حالت n(n-1)/2 مقایسه و حافظه ثابت دارد. روش مجموعه در شرایط متعارف هش، زمان مورد انتظار O(n) و فضای O(n) دارد؛ کران بدترین حالت به برخوردهای هش وابسته است. ناوردا seen مجموعه مقادیر دیده‌شده است؛ اگر عضو جدید در آن باشد تکرار قطعی است. برای ورودی تهی False.

```python
def duplicate_pairs(values):
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            if values[i] == values[j]:
                return True
    return False


def duplicate_seen(values):
    seen = set()
    for value in values:
        if value in seen:
            return True
        seen.add(value)
    return False

for f in [duplicate_pairs, duplicate_seen]:
    assert f([2, 5, 2]) is True
    assert f([]) is False
```

معیار پذیرش: assertها بدون خطا اجرا شوند.


### پاسخ 15 — طراحی آزمون طبقه‌بندی

جدول مرزی در ادامه آمده است. -1،21،True و رشته "10" نامعتبرند. 0,9 رد؛ 10,11,20 قبول. 10.5 هم نامعتبر است. آزمون 10 خطای رایج > را آشکار می‌کند. تست‌های پروژه نیز نوع داده نامعتبر را پوشش می‌دهند.

| Input | Expected |
|---|---|
| `-1` | Invalid |
| `0` | Fail |
| `9` | Fail |
| `10` | Pass |
| `11` | Pass |
| `20` | Pass |
| `21` | Invalid |
| `True` | Invalid |
| `"10"` | Invalid |
| `10.5` | Invalid |


## اشکال‌زدایی


### پاسخ 16 — انباره در محل اشتباه

انباره هر دور صفر می‌شود؛ خروجی ۲ به جای ۱۳ است. برای لیست تهی حتی ممکن است total تعریف نشده باشد. مقداردهی باید خارج از حلقه باشد.

```python
total = 0
for x in [4, 7, 2]:
    total += x
assert total == 13
```

معیار پذیرش: assertها بدون خطا اجرا شوند.


### پاسخ 17 — خطای اندیس

اندیس‌های ۰،۱،۲ تولید می‌شوند؛ ۵ و ۸ چاپ و سپس IndexError. ورودی تهی کوچک‌ترین نمونه است، زیرا range(1) اندیس صفر را تولید می‌کند. اصلاح `range(len(values))` یا پیمایش مستقیم.

```python
values = [5, 8]
result = []
for value in values:
    result.append(value)
assert result == [5, 8]
```

معیار پذیرش: assertها بدون خطا اجرا شوند.


### پاسخ 18 — عدم پیشرفت جست‌وجوی دودویی

low=0,high=1,mid=0، مقدار ۲ کوچک‌تر است؛ low دوباره صفر می‌شود. تمام وضعیت تکرار می‌شود و حلقه خاتمه ندارد. اصلاح low=mid+1، در گام بعد low=1,mid=1 و پاسخ 1. آزمون رگرسیون دو عضو کافی است.


## چالشی


### پاسخ 19 — سکه و شکست Greedy

روش حریصانه 4+1+1 و بهینه 3+3 است. برای مبلغ k، اگر آخرین سکه c باشد، جواب کمینه 1+best[k-c] بین همه cهای مجاز است. best[0]=0؛ از کوچک به بزرگ پر می‌کنیم. با استقرا روی k و حذف آخرین سکه صحت برقرار است. چون سکه ۱ هست همه مبالغ قابل ساخت‌اند. زمان O(amount*3)، فضای O(amount)؛ نسبت به تعداد بیت‌های amount شبه‌چندجمله‌ای است. این مقدمه برنامه‌ریزی پویا است.

```python
def min_coins(amount):
    if type(amount) is not int or amount < 0:
        raise ValueError("invalid amount")
    best = [0] * (amount + 1)
    for k in range(1, amount + 1):
        best[k] = min(1 + best[k-c] for c in (1, 3, 4) if c <= k)
    return best[amount]

assert min_coins(6) == 2
assert min_coins(0) == 0
assert min_coins(8) == 2
```

معیار پذیرش: assertها بدون خطا اجرا شوند.


### پاسخ 20 — آمار تک‌پیمایش و ویژگی‌ها

شروع min=max=عضو اول و total=passed=count=0؛ پس از k عضو، انباره‌ها مجموع و تعداد قبول k عضو را نگه می‌دارند و اگر k>=1 باشد extrema درست‌اند. پایان k=n. میانگین دقیق Fraction(total,n) است؛ برای نمونه 39/3=13. ویژگی‌ها: count=passed+failed، min<=mean<=max، جابه‌جایی ترتیب ورودی آمار را تغییر نمی‌دهد. در پروژه همین رویکرد با اعتبارسنجی کامل پیاده‌سازی شده است.

```python
from fractions import Fraction


def stats(values):
    if not values:
        raise ValueError("empty list")
    total = passed = count = 0
    low = high = values[0]
    for x in values:
        count += 1
        total += x
        passed += int(x >= 10)
        low = min(low, x)
        high = max(high, x)
    return count, passed, count-passed, low, high, Fraction(total, count)

r = stats([9, 10, 20])
assert r == (3, 2, 1, 9, 20, 13)
assert r[0] == r[1] + r[2]
assert r[3] <= r[5] <= r[4]
assert r == stats([20, 9, 10])
```

معیار پذیرش: assertها بدون خطا اجرا شوند.
