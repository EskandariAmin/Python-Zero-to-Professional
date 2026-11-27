# فعالیت عملی — آزمایشگاه نمایش داده (Data Representation Lab)

[جزوه](../README.md) · [کد](data_lab.py) · [تست‌ها](test_data_lab.py)

## مسئله و نیازمندی‌ها

ابزاری طراحی کنید که برای عدد صحیح و عرض مشخص، نمایش باینری، Octal، Hex، ترتیب بایت و تفسیر signed/unsigned را گزارش کند؛ و برای متن، تعداد Code point، بایت UTF-8 و Hex را نشان دهد. این فعالیت برای فهم نمایش داده است، نه ساخت مبدل عمومی همه فرمت‌ها. عرض‌های ۸، ۱۶، ۳۲ و ۶۴ بیت مجازند؛ سرریز رد می‌شود و wrap پنهان نداریم. متن تا ۴۰۹۶ Code point پذیرفته می‌شود و Encoding نامعتبر خطا دارد.

```mermaid
flowchart TD
    I[Input and mode] --> M{Mode}
    M -->|integer| V[Check width and range]
    M -->|text| T[Check length and encode UTF-8]
    V --> B[Convert to fixed-width bytes]
    B --> R[Create representation report]
    T --> R
    R --> J[Print JSON]
    V -->|invalid| X[Report error]
    T -->|invalid| X
```

## مراحل پیشنهادی

۱. روی کاغذ برای عدد -5، عرض 8 و signed=true خروجی را پیش‌بینی کنید. ۲. همان بایت را unsigned تفسیر کنید. ۳. طول و Hex کلمه «سلام» را محاسبه کنید. ۴. توابع مستقل را در فایل پیاده‌سازی کنید. ۵. رابط خط فرمان را اضافه کنید. ۶. تست‌های مرزی را اجرا کنید.

در پوشه جلسه:

```bash
python mini-project/data_lab.py integer -5 --signed
python mini-project/data_lab.py integer 4660 --width 16
python mini-project/data_lab.py text "سلام"
python -m unittest discover -s mini-project -p "test_*.py" -v
```

نمونه خروجی دستور اول:

```json
{
  "decimal": -5,
  "width": 8,
  "signed": true,
  "binary": "11111011",
  "octal": "373",
  "hex": "fb",
  "big_endian": "fb",
  "little_endian": "fb",
  "unsigned_value": 251,
  "signed_value": -5
}
```

در گزارش integer، نمایش octal و hex از الگوی بیت خام است، نه نمایش علامت‌دار ریاضی. در گزارش متن، `characters` فهرست Code pointهاست نه Grapheme clusterها. خروجی JSON با `ensure_ascii=True` برای سازگاری Terminal انتخاب شده است؛ این ویژگی Encoding داخلی داده را تغییر نمی‌دهد.

## تشریح اجزای کد

- `integer_report`: نوع و عرض را بررسی می‌کند؛ low/high بازه مجاز را مشخص می‌کنند. `to_bytes` عدد را در عرض ثابت سریال می‌کند. `from_bytes` همان داده را با دو قرارداد علامت تفسیر می‌کند. قالب f-string صفرهای پیشرو را حفظ می‌کند.
- `text_report`: ابتدا طول را محدود می‌کند؛ encode داده UTF-8 را می‌سازد؛ سپس گزارش Code point و بایت را ایجاد می‌کند. آزمون round-trip تأیید می‌کند Decode همان رشته را بازیابی کرده است.
- `main`: با argparse دو زیرفرمان دارد؛ خطای ورودی را به پیام قابل خواندن تبدیل می‌کند و JSON می‌نویسد. منطق تبدیل مستقل از رابط کاربر است، بنابراین تست آن ساده است.

در این جلسه لازم نیست argparse، JSON، توابع یا تست را کاملاً یاد بگیرید؛ آن‌ها در جلسات آینده تدریس می‌شوند. تمرکز بر پیش‌بینی نتیجه و قرارداد نمایش است.

## معیار پذیرش

- عدد 255 در عرض 8 بدون علامت پذیرفته و 256 رد شود؛ -128 و 127 در signed پذیرفته شوند و -129 و 128 رد شوند.
- -5 در signed هشت‌بیتی `fb` باشد؛ مقدار unsigned همان الگو 251 باشد.
- 4660 در عرض 16 دارای Big-endian `1234` و Little-endian `3412` باشد.
- «سلام» ۴ Code point و ۸ بایت داشته باشد؛ داده قابل بازیابی باشد.
- رشته خالی معتبر و ورودی خارج از محدودیت رد شود.
- همه تست‌های فایل همراه موفق باشند.

## توسعه اختیاری

رابط تعاملی بسازید؛ گزارش float و نمایش IEEE 754 را اضافه کنید؛ یا قالب پیام تمرین ۱۹ را پیاده‌سازی کنید. برای هر قابلیت جدید ابتدا قرارداد و حالت‌های مرزی را بنویسید. پروژه نمونه عمداً فایل ورودی حجیم، پروتکل شبکه و رابط گرافیکی ندارد.
