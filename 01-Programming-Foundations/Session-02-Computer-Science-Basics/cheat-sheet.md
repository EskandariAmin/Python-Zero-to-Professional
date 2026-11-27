# چکیده جلسه دوم

[جزوه اصلی](README.md)

| مفهوم | رابطه / نکته |
| --- | --- |
| CPU | Fetch → Decode → Execute؛ ISA قرارداد و Microarchitecture پیاده‌سازی است. |
| زمان CPU | IC × CPI / Frequency (Hz) |
| AMAT | Hit time + Miss rate × Miss penalty (اضافی) |
| صفحه | page = address // page_size; offset = address % page_size |
| ظرفیت | 1 B = 8 bit؛ 1 MB = 10**6 B؛ 1 MiB = 2**20 B |
| فضای آدرس | 2**n بایت برای آدرس n بیتی و آدرس‌دهی بایتی |
| unsigned | 0 تا 2**n - 1 |
| signed مکمل دو | -2**(n-1) تا 2**(n-1) - 1 |
| مکمل دو | معکوس بیت‌ها + ۱؛ در عرض ثابت |
| Hex / Octal | هر رقم چهار / سه بیت |
| Endianness | ترتیب بایت‌ها، نه ترتیب رقم‌های متنی |
| binary64 | 1 علامت، 11 نما، 52 کسر؛ Bias=1023 |
| Unicode | Code point؛ UTF-8 کدگذاری متغیر ۱ تا ۴ بایت |

```python
print(int('101101', 2))     # 45
print(format(45, '08b'))   # 00101101
print(hex(45))             # 0x2d
print((-5).to_bytes(1, 'big', signed=True).hex())  # fb
print(int.from_bytes(bytes.fromhex('fb'), 'big', signed=True))  # -5
print((255 + 1) & 255)     # 0, explicit wrap
print((0x1234).to_bytes(2, 'little').hex())  # 3412
print(ord('س'))            # 1587
print(len('سلام'.encode('utf-8')))  # 8
```

پیش از سریال‌سازی، عرض، علامت، ترتیب بایت و Encoding را مشخص کنید. برای float تقریبی `math.isclose` و برای پول `Decimal` از رشته با سیاست گردکردن مناسب را به کار ببرید. برای فایل متنی Encoding صریح انتخاب کنید. زمان و حافظه شیء را اندازه بگیرید، نه اینکه از تعداد بیت داده خام حدس بزنید.
