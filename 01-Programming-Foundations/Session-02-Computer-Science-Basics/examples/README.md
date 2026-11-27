# مثال‌های اجرایی جلسه دوم

[بازگشت به جزوه](../README.md)

برای اجرای هر مثال از پوشه جلسه، دستور `python examples/NAME.py` را با نام فایل جایگزین کنید. نصب رسمی در جلسه ۴ است. خروجی‌ها در محیط آزمون ثبت شده‌اند؛ خروجی‌های سیستم و زمان‌بندی نمونه‌اند. ساختارهای حلقه، تابع، شرط و ماژول در جلسات آینده کامل تدریس می‌شوند.

| فایل | موضوع |
| --- | --- |
| [01_logic_gates.py](01_logic_gates.py) | گیت‌های منطقی و نیم‌جمع‌کننده |
| [02_toy_cpu.py](02_toy_cpu.py) | ماشین فرضی و چرخه دستور |
| [03_units.py](03_units.py) | واحدهای ظرفیت و نرخ انتقال |
| [04_radix.py](04_radix.py) | نمایش عدد در مبناهای مختلف |
| [05_manual_conversion.py](05_manual_conversion.py) | الگوریتم تقسیم متوالی |
| [06_binary_addition.py](06_binary_addition.py) | عرض ثابت و سرریز |
| [07_twos_complement.py](07_twos_complement.py) | تفسیر signed و unsigned |
| [08_endianness.py](08_endianness.py) | ترتیب بایت |
| [09_bit_length.py](09_bit_length.py) | حداقل بیت و اندازه شیء |
| [10_ieee754.py](10_ieee754.py) | کالبدشکافی binary64 |
| [11_float_precision.py](11_float_precision.py) | دقت float و راه‌حل‌های جایگزین |
| [12_unicode_utf8.py](12_unicode_utf8.py) | Code point و UTF-8 |
| [13_unicode_normalize.py](13_unicode_normalize.py) | نرمال‌سازی و خطای کدگذاری |
| [14_file_bytes.py](14_file_bytes.py) | فایل متنی و باینری در پوشه موقت |
| [15_system_info.py](15_system_info.py) | مشاهده فرایند و معماری میزبان |
| [16_locality.py](16_locality.py) | آزمایش کیفی Locality و زمان اجرا |
| [17_virtual_address.py](17_virtual_address.py) | ترجمه آدرس در مدل صفحه‌ای فرضی |
| [18_cpu_cache_models.py](18_cpu_cache_models.py) | مدل ساده CPI و AMAT |

## مثال 01 — گیت‌های منطقی و نیم‌جمع‌کننده

```python
for a, b in [(0, 0), (0, 1), (1, 0), (1, 1)]:
    print(a, b, a & b, a | b, a ^ b, a ^ 1)
print('1 + 1:', 1 & 1, 1 ^ 1)
```

خروجی مورد انتظار:

```text
0 0 0 0 0 1
0 1 0 1 1 1
1 0 0 1 1 0
1 1 1 1 0 0
1 + 1: 1 0
```

**تشریح:** حلقه چهار ترکیب ممکن را می‌سازد؛ & اشتراک بیت‌ها، | اجتماع و ^ اختلاف بیت‌هاست. a ^ 1 برای یک بیت معادل NOT است؛ ~ در Python نتیجه عدد صحیح علامت‌دار می‌دهد. خط آخر ابتدا Carry و سپس Sum را چاپ می‌کند.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.

## مثال 02 — ماشین فرضی و چرخه دستور

```python
program = [('LOAD', 5), ('ADD', 3), ('STORE', 'result'), ('HALT', None)]
register = 0
memory = {}
for pc, (operation, operand) in enumerate(program):
    if operation == 'LOAD':
        register = operand
    elif operation == 'ADD':
        register += operand
    elif operation == 'STORE':
        memory[operand] = register
    print(pc, operation, register, memory)
    if operation == 'HALT':
        break
```

خروجی مورد انتظار:

```text
0 LOAD 5 {}
1 ADD 8 {}
2 STORE 8 {'result': 8}
3 HALT 8 {'result': 8}
```

**تشریح:** program فهرست دستورها و عملوندهاست. enumerate نقش PC ساده را بازی می‌کند. if/elif دستور را رمزگشایی می‌کند و عملیات ثبات یا حافظه را تغییر می‌دهد. HALT حلقه را متوقف می‌کند. این شبیه‌ساز پرش و زمان‌بندی سخت‌افزاری ندارد.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.

## مثال 03 — واحدهای ظرفیت و نرخ انتقال

```python
capacity = 500 * 10**9
print(f'{capacity / 2**30:.2f} GiB')
print('100 Mbps:', 100 / 8, 'MB/s')
print('RGB bytes:', 1920 * 1080 * 3)
print('PCM bytes:', 48000 * 10 * 2 * 2)
```

خروجی مورد انتظار:

```text
465.66 GiB
100 Mbps: 12.5 MB/s
RGB bytes: 6220800
PCM bytes: 1920000
```

**تشریح:** توان ۱۰ برای SI و توان ۲ برای IEC است. تقسیم بر ۸ نرخ بیت را به بایت تبدیل می‌کند. RGB سه بایت برای هر پیکسل و PCM دو بایت برای هر نمونه هر کانال دارد. f-string خروجی را تا دو رقم اعشار قالب‌بندی می‌کند.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.

## مثال 04 — نمایش عدد در مبناهای مختلف

```python
value = 0b101101
print(value, 0o55, 0x2d)
print(bin(value), oct(value), hex(value))
print(format(value, '08b'))
print(int('2D', 16), int('101', 2))
```

خروجی مورد انتظار:

```text
45 45 45
0b101101 0o55 0x2d
00101101
45 5
```

**تشریح:** Literalهای متفاوت مقدار یکسان می‌سازند. توابع bin و oct و hex متن تولید می‌کنند. format عرض حداقل و صفرهای پیشرو می‌دهد. int رشته را با مبنایمشخص شده به مقدار عددی تبدیل می‌کند.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.

## مثال 05 — الگوریتم تقسیم متوالی

```python
def to_base(number, base):
    if number < 0 or not 2 <= base <= 16:
        raise ValueError('nonnegative number, base 2..16 required')
    digits = '0123456789ABCDEF'
    result = ''
    while number:
        number, remainder = divmod(number, base)
        result = digits[remainder] + result
    return result or '0'

for base in (2, 8, 10, 16):
    print(base, to_base(214, base))
print(to_base(0, 2))
```

خروجی مورد انتظار:

```text
2 11010110
8 326
10 214
16 D6
0
```

**تشریح:** divmod خارج‌قسمت و باقی‌مانده را هم‌زمان می‌دهد. هر باقی‌مانده به سمت چپ نتیجه اضافه می‌شود تا ترتیب درست حفظ شود. حالت صفر جداگانه مدیریت می‌شود. تابع برای اعداد صحیح نامنفی طراحی شده است.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.

## مثال 06 — عرض ثابت و سرریز

```python
print(127 + 1, 255 + 1)
print(format((127 + 1) & 0xff, '08b'))
print((255 + 1) & 0xff)
try:
    print((256).to_bytes(1, 'big'))
except OverflowError:
    print('Does not fit in one byte')
```

خروجی مورد انتظار:

```text
128 256
10000000
0
Does not fit in one byte
```

**تشریح:** int به ۸ بیت محدود نیست. ماسک فقط بیت‌های پایین را حفظ می‌کند و wrap را عمداً شبیه‌سازی می‌کند. to_bytes بدون wrap خودکار مقدار خارج از بازه را رد می‌کند.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.

## مثال 07 — تفسیر signed و unsigned

```python
for number in (-128, -5, -1, 0, 127):
    data = number.to_bytes(1, 'big', signed=True)
    raw = int.from_bytes(data, 'big')
    signed = int.from_bytes(data, 'big', signed=True)
    print(f'{raw:08b}', raw, signed)
print(bin(-5))
```

خروجی مورد انتظار:

```text
10000000 128 -128
11111011 251 -5
11111111 255 -1
00000000 0 0
01111111 127 127
-0b101
```

**تشریح:** signed=True اجازه ذخیره مقدار منفی را در مکمل دو می‌دهد. همان بایت با signed=False پیش‌فرض نامنفی تفسیر می‌شود. bin(-5) متن علامت‌دار می‌دهد، نه نمایش ثابت عرض.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.

## مثال 08 — ترتیب بایت

```python
n = 0x12345678
big = n.to_bytes(4, 'big')
little = n.to_bytes(4, 'little')
print(big.hex(), little.hex())
print(int.from_bytes(little, 'little'))
print(int.from_bytes(little, 'big'))
```

خروجی مورد انتظار:

```text
12345678 78563412
305419896
2018915346
```

**تشریح:** عدد را در چهار بایت سریال می‌کنیم. hex نمای متنی بایت‌هاست. خواندن با قرارداد یکسان مقدار را بازیابی می‌کند؛ خواندن با قرارداد مخالف مقدار دیگری می‌دهد.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.

## مثال 09 — حداقل بیت و اندازه شیء

```python
import sys
for n in (0, 1, 255, 256, 2**100):
    print(n, n.bit_length(), sys.getsizeof(n))
```

خروجی نمونه (وابسته به محیط):

```text
0 0 28
1 1 28
255 8 28
256 9 28
1267650600228229401496703205376 101 40
```

**تشریح:** bit_length برای قدر مطلق عدد، بدون بیت علامت، حداقل بیت لازم را می‌دهد و برای صفر برابر صفر است. getsizeof اندازه مستقیم شیء را در پیاده‌سازی جاری گزارش می‌کند؛ ستون آخر متغیر است.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.

## مثال 10 — کالبدشکافی binary64

```python
import struct
value = 6.5
data = struct.pack('>d', value)
bits = format(int.from_bytes(data, 'big'), '064b')
print(data.hex())
print(bits[0], bits[1:12], bits[12:])
print(int(bits[1:12], 2) - 1023)
```

خروجی مورد انتظار:

```text
401a000000000000
0 10000000001 1010000000000000000000000000000000000000000000000000
2
```

**تشریح:** struct مقدار را در قالب IEEE binary64 با ترتیب بزرگ قرار می‌دهد. ۶۴ بیت به علامت، ۱۱ بیت نما و ۵۲ بیت کسر تقسیم می‌شود. برای این عدد نرمال، کم کردن Bias نمای واقعی را می‌دهد.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.

## مثال 11 — دقت float و راه‌حل‌های جایگزین

```python
import math
from decimal import Decimal
from fractions import Fraction
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))
print(Decimal('0.1') + Decimal('0.2'))
print(Fraction(1, 10) + Fraction(2, 10))
print(float(2**53) == float(2**53 + 1))
```

خروجی مورد انتظار:

```text
0.30000000000000004
False
True
0.3
3/10
True
```

**تشریح:** math.isclose مقایسه تقریبی است. Decimal از رشته و Fraction نمایش دقیق مقادیر مورد نظر این مثال را فراهم می‌کنند. در binary64، ۲ به توان ۵۳ و عدد صحیح بعدی ممکن است به یک float گرد شوند.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.

## مثال 12 — Code point و UTF-8

```python
for char in ('A', 'س', '€', '😀'):
    data = char.encode('utf-8')
    print(f'U+{ord(char):04X}', data.hex(), len(data))
text = 'سلام'
encoded = text.encode('utf-8')
print(len(text), len(encoded), encoded.hex())
print(encoded.decode('utf-8'))
```

خروجی مورد انتظار:

```text
U+0041 41 1
U+0633 d8b3 2
U+20AC e282ac 3
U+1F600 f09f9880 4
4 8 d8b3d984d8a7d985
سلام
```

**تشریح:** ord شماره Code point را می‌دهد؛ encode بایت‌ها را تولید می‌کند؛ len روی bytes تعداد بایت‌ها و روی str تعداد Code pointهاست. decode با قرارداد درست متن را بازیابی می‌کند.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.

## مثال 13 — نرمال‌سازی و خطای کدگذاری

```python
import unicodedata
first = 'e\u0301'
second = 'é'
print(len(first), len(second), first == second)
print(unicodedata.normalize('NFC', first) == second)
try:
    bytes([255]).decode('utf-8')
except UnicodeDecodeError:
    print('Invalid UTF-8')
print(repr(bytes([255]).decode('utf-8', errors='replace')))
```

خروجی مورد انتظار:

```text
2 1 False
True
Invalid UTF-8
'�'
```

**تشریح:** رشته اول دو Code point و رشته دوم یک Code point دارد. NFC آن‌ها را در این مثال هم‌ارز می‌کند. بایت ff به تنهایی UTF-8 معتبر نیست؛ replace کاراکتر جایگزین تولید می‌کند و داده اصلی حفظ نمی‌شود.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.

## مثال 14 — فایل متنی و باینری در پوشه موقت

```python
from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as directory:
    path = Path(directory) / 'sample.txt'
    path.write_text('سلام', encoding='utf-8')
    print(path.stat().st_size)
    print(path.read_bytes().hex())
    print(path.read_text(encoding='utf-8'))
```

خروجی مورد انتظار:

```text
8
d8b3d984d8a7d985
سلام
```

**تشریح:** TemporaryDirectory یک پوشه موقت اختصاصی می‌سازد و پس از پایان پاک می‌کند. write_text با UTF-8 متن را ذخیره می‌کند؛ stat اندازه فایل و read_bytes داده خام را می‌دهد. نمونه بدون دست‌کاری فایل‌های کاربر اجرا می‌شود.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.

## مثال 15 — مشاهده فرایند و معماری میزبان

```python
import os
import platform
import sys
import struct
print('Implementation:', platform.python_implementation())
print('Architecture:', platform.machine())
print('Pointer bits:', struct.calcsize('P') * 8)
print('Logical CPUs:', os.cpu_count())
print('Byte order:', sys.byteorder)
print('PID:', os.getpid())
```

خروجی نمونه (وابسته به محیط):

```text
Implementation: CPython
Architecture: x86_64
Pointer bits: 64
Logical CPUs: 5
Byte order: little
PID: 2127
```

**تشریح:** platform اطلاعات پیاده‌سازی و معماری را می‌دهد. P اندازه اشاره‌گر بومی همین فرایند است، نه تعداد بیت آدرس فیزیکی. CPU count تعداد منطقی گزارش‌شده است. PID و سایر مقادیر به محیط وابسته‌اند.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.

## مثال 16 — آزمایش کیفی Locality و زمان اجرا

```python
from statistics import median
from time import perf_counter

size = 2**20
stride = 64
data = bytearray([1]) * size

def sequential():
    total = 0
    for index in range(size):
        total += data[index]
    return total

def strided():
    total = 0
    for offset in range(stride):
        for index in range(offset, size, stride):
            total += data[index]
    return total

results = {'sequential': [], 'strided': []}
for trial in range(5):
    order = [('sequential', sequential), ('strided', strided)]
    if trial % 2:
        order.reverse()
    for name, function in order:
        start = perf_counter()
        total = function()
        elapsed = perf_counter() - start
        assert total == size
        results[name].append(elapsed)
for name, samples in results.items():
    print(f'{name}: median {median(samples):.6f} s')
```

خروجی نمونه (وابسته به محیط):

```text
sequential: median 0.030742 s
strided: median 0.029823 s
```

**تشریح:** دو تابع تمام بایت‌های یک آرایه را با ترتیب متفاوت می‌خوانند. پنج تکرار با ترتیب متناوب انجام می‌شود؛ assert برابری نتیجه را کنترل می‌کند. زمان‌های چاپی وابسته به محیط‌اند؛ این آزمایش اثر مفسر و Cache را از هم جدا نمی‌کند و نتیجه قطعی درباره سخت‌افزار نمی‌دهد.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.

## مثال 17 — ترجمه آدرس در مدل صفحه‌ای فرضی

```python
page_size = 4096
virtual_address = 8300
page, offset = divmod(virtual_address, page_size)
page_table = {2: 7}
physical = page_table[page] * page_size + offset
print(page, offset, physical)
```

خروجی مورد انتظار:

```text
2 108 28780
```

**تشریح:** تقسیم صحیح شماره صفحه و باقی‌مانده Offset را می‌دهد. دیکشنری فرضی صفحه مجازی را به قاب فیزیکی نگاشت می‌کند. این کد آدرس واقعی سیستم‌عامل را نمی‌خواند.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.

## مثال 18 — مدل ساده CPI و AMAT

```python
instructions = 600_000_000
cpi = 1.5
frequency = 3_000_000_000
print('CPU seconds:', instructions * cpi / frequency)
for miss_rate in (0.05, 0.10):
    print('AMAT ns:', 2 + miss_rate * 80)
```

خروجی مورد انتظار:

```text
CPU seconds: 0.3
AMAT ns: 6.0
AMAT ns: 10.0
```

**تشریح:** فرمول اول تعداد چرخه را به زمان تبدیل می‌کند. فرمول دوم زمان hit را با جریمه متوسط miss جمع می‌کند. این پارامترها فرضی‌اند و Benchmark واقعی نیستند.

آزمایش کنید: یک ورودی یا پارامتر نمونه را تغییر دهید و قبل از اجرا نتیجه را با مدل توضیح داده‌شده پیش‌بینی کنید. برای نمونه‌های زمان‌بندی، به جای برابری عدد زمان، برابری نتیجه محاسبه را بررسی کنید.
