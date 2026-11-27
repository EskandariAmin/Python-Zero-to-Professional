# فعالیت عملی جلسه سوم — Grade Analysis Lab

[بازگشت به جلسه](../README.md) · [کد پروژه](grade_lab.py) · [تست‌ها](test_grade_lab.py)

## مسئله و معیار پذیرش

یک مدرس می‌خواهد بدون وابستگی جانبی، آمار نمرات کلاس را دریافت کند. این ابزار CLI یک لیست غیرتهی از نمرات صحیح ۰ تا ۲۰ می‌پذیرد؛ آستانه قبولی پیش‌فرض ۱۰ و قابل تغییر در همین دامنه است. نمره برابر آستانه قبول است. برنامه داده غلط را با خطای روشن رد می‌کند و آمار ناقص ارائه نمی‌دهد. این قرارداد آموزشی است، نه سیاست عمومی دانشگاه‌ها.

| ورودی | رفتار |
|---|---|
| 9, 10, 20 | مجموع 39، قبول 2، رد 1، میانگین 13 |
| 0 | کمینه و بیشینه 0، رد 1 |
| 1, 2, 2 | میانگین دقیق 5/3 و نمایش تقریبی 1.67 |
| لیست تهی | خطا |
| 21 یا -1 | خطا با اندیس داده نامعتبر |
| True، رشته یا اعشاری در API | خطا (CLI رشته‌های ورودی را به int تبدیل می‌کند) |

## طراحی و تجزیه

```mermaid
flowchart TD
    A[CLI arguments] --> B[Parse integers]
    B --> C[Analyze grades]
    C --> D{Valid threshold and nonempty input?}
    D -->|No| E[Error]
    D -->|Yes| F[Initialize accumulators]
    F --> G{More scores?}
    G -->|Yes| H{Valid score?}
    H -->|No| E
    H -->|Yes| I[Update count, sum, pass, min, max]
    I --> G
    G -->|No| J[Compute failed and exact mean]
    J --> K[Format report]
    K --> L[Print report]
```

- `valid_score`: فقط نوع صحیح دقیق و بازه مجاز را می‌پذیرد. Boolean پذیرفته نیست.
- `analyze_grades`: مستقل از Terminal؛ داده را تغییر نمی‌دهد و نتیجه را بازمی‌گرداند. `enumerate` هم اندیس صفرمبنا و هم مقدار را به حلقه می‌دهد.
- `format_report`: دیکشنری نتیجه را به متن تبدیل می‌کند. `Fraction` در ماژول استاندارد نسبت دقیق نگه می‌دارد؛ `float` و قالب `.2f` فقط برای نمایش تقریبی است.
- `main`: آرگومان‌های خط فرمان را می‌خواند؛ `argparse` در خطای ورودی با وضعیت خروج ۲ پایان می‌یابد.

## شبه‌کد

```text
ALGORITHM analyze(scores, threshold)
    IF threshold invalid OR scores not a nonempty list or tuple
        REPORT error
    count ← 0; total ← 0; passed ← 0
    minimum ← NONE; maximum ← NONE
    FOR each score WITH index IN scores
        IF score invalid
            REPORT error at index
        count ← count + 1
        total ← total + score
        IF score ≥ threshold
            passed ← passed + 1
        IF minimum is NONE OR score < minimum
            minimum ← score
        IF maximum is NONE OR score > maximum
            maximum ← score
    END FOR
    failed ← count - passed
    mean ← EXACT_FRACTION(total, count)
    RETURN count, total, passed, failed, minimum, maximum, mean
END ALGORITHM
```

## Trace Table و ناوردا

برای ورودی `[9, 10, 20]` و threshold=10، مقادیر پس از پردازش هر عضو:

| k | score | count | total | passed | minimum | maximum |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | — | 0 | 0 | 0 | None | None |
| 1 | 9 | 1 | 9 | 0 | 9 | 9 |
| 2 | 10 | 2 | 19 | 1 | 9 | 10 |
| 3 | 20 | 3 | 39 | 2 | 9 | 20 |

ناوردا: پس از k عضو معتبر، count=k و total مجموع k عضو اول و passed تعداد اعضای قبول در همان بخش است. extrema برای k>0 کمینه و بیشینه آن بخش است و برای k=0 هنوز None است. هر دور یک عضو اعتبارسنجی و اضافه می‌کند؛ اگر نامعتبر باشد خطا می‌دهد و گزارش نهایی ندارد. برای ورودی معتبر تعداد دورها n و پس‌شرط همان آمار کل است. چون ورودی غیرتهی است، تقسیم بر صفر رخ نمی‌دهد.

زمان یک پیمایش Θ(n) و فضای اضافی O(1) در مدل واحد هزینه (ورودی و خروجی ثابت‌تعداد فیلد جدا، اندازه اعداد صحیح و هزینه ساخت Fraction در تحلیل دقیق‌تر مؤثرند). CLI خود لیست ورودی را ذخیره می‌کند، پس مصرف کل حافظه شامل ورودی O(n) است. این ابزار آموزشی سقف طول ورودی ندارد؛ در سرویس عمومی محدودیت منابع و اندازه لازم است.

## اجرا

از پوشه جلسه سوم:

```bash
python mini-project/grade_lab.py 9 10 20
```

```text
Count: 3
Total: 39
Passed: 2
Failed: 1
Min: 9
Max: 20
Mean (exact): 13
Mean (approx): 13.00
```

```bash
python mini-project/grade_lab.py 9 10 20 --threshold 20
python mini-project/grade_lab.py 1 2 2
python mini-project/grade_lab.py 21
python -m unittest discover -s mini-project -p "test_*.py" -v
```

آزمون‌ها شامل ۱۶ متد تست هستند: حالت عادی، تک‌عضوی، مرز قبولی، آستانه سفارشی، میانگین کسری، ورودی خالی یا نامعتبر، عدم تغییر داده، تغییر ترتیب، بررسی تمام نمرات تک‌عضوی، ویژگی‌های ۸۴ لیست کوچک (طول ۱ تا ۳ از چهار مقدار)، گزارش و CLI. `subTest` موارد متعدد را در یک تست نام‌گذاری می‌کند. تعداد متد تست با تعداد ورودی‌های بررسی‌شده یکی نیست. `unittest` در کتابخانه استاندارد است و آموزش کامل آن جلسه ۵۰ است.

## تکلیف توسعه مستقل

۱. شمارش نمرات ممتاز (حداقل ۱۷) را با یک انباره تازه اضافه کنید و برای ۱۶، ۱۷ و ۱۸ تست بنویسید.

۲. قرارداد را برای نمرات اعشاری دقیق گسترش دهید؛ درباره نمایش Decimal، ورودی رشته و ممنوعیت NaN تصمیم بگیرید. نسخه فعلی عمداً این موارد را نمی‌پذیرد.

۳. برای گزارش توزیع نمره، یک فهرست ۲۱ خانه‌ای ایجاد کنید. هر خانه تعداد رخداد نمره متناظر را نگه دارد. آزمون کنید که مجموع فراوانی‌ها count باشد. درباره تغییر فضای اضافی برای دامنه نمره نامحدود استدلال کنید.

۴. ابتدا بدون مشاهده کد پروژه، نسخه خودتان را از روی شبه‌کد بنویسید؛ سپس با تست‌های ارائه‌شده مقایسه کنید. معیار تکمیل: صحت مثال دستی، همه تست‌ها، توضیح ناوردا، و عدم تغییر داده ورودی.
