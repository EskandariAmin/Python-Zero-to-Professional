# Cheat Sheet — تفکر الگوریتمی

[بازگشت](README.md)

## فرایند حل مسئله

`Problem → Specification → Examples → Algorithm → Trace → Code → Tests → Review`

| مفهوم | یادآوری |
|---|---|
| Decomposition | تقسیم بر اساس مسئولیت |
| Abstraction | نگه داشتن داده مرتبط با هدف |
| Pattern recognition | شناسایی ساختار مشترک مسائل |
| Precondition | فرض ورود معتبر |
| Postcondition | تضمین خروجی |
| Loop invariant | گزاره برقرار در نقطه ثابت هر دور |
| Variant | مقدار نامنفی کاهنده برای اثبات خاتمه |
| Counterexample | یک ورودی که ادعای عمومی را رد می‌کند |

## ساختارهای پایه

```python
x = 5                   # sequence
if x >= 0:              # selection
    print(x)
for i in range(3):      # i = 0, 1, 2
    print(i)
while x > 0:            # iteration
    x -= 1
```

## الگوهای پرتکرار

| الگو | مقدار اولیه | به‌روزرسانی |
|---|---|---|
| Sum | `total = 0` | `total += x` |
| Count | `count = 0` | `count += 1` در صورت شرط |
| Maximum | `best = values[0]` | اگر x بزرگ‌تر است، best=x |
| First match | خروجی پیش‌فرض `-1` | بازگشت اندیس اولین تطابق |
| Binary search | `low=0`, `high=n-1` | پس از probe، `low=mid+1` یا `high=mid-1` |
| GCD | `a,b` نامنفی | `a,b = b,a%b` تا b صفر شود |

## پیچیدگی در مدل واحد هزینه

| الگوریتم | بدترین زمان | فضای اضافی |
|---|---|---|
| Sum / Maximum | Θ(n) | O(1) |
| Linear search | Θ(n) | O(1) |
| Binary search (sorted input, index-based) | Θ(log n) | O(1) |
| All pairs (no output stored) | Θ(n²) | O(1) |
| Duplicate detection using set | O(n) زمان مورد انتظار، نه تضمین بدترین حالت | O(n) |

جمع دو حلقه خطی متوالی 2n است؛ تعداد زوج‌ها n(n-1)/2 است. اندازه داده، مدل هزینه و حالت مورد تحلیل را صریح تعیین کنید.

## کنترل صحت

1. ناوردا در شروع برقرار است.
2. بدنه آن را حفظ می‌کند.
3. شرط پایان همراه با ناوردا پس‌شرط را نتیجه می‌دهد.
4. تابع کاهنده نامنفی، خاتمه را تضمین می‌کند.

## چک‌لیست آزمون

تهی، تک‌عضوی، حد پایین/بالا، قبل/روی/بعد آستانه، تکرار، نوع نامعتبر، عدم تغییر داده، ویژگی‌های عمومی و حالت نبود پاسخ. ابتدا نتیجه مورد انتظار را مستقل تعیین کنید. `assert` جای اعتبارسنجی ورودی خارجی نیست.

```bash
python examples/10_binary_search.py
python mini-project/grade_lab.py 9 10 20
python -m unittest discover -s mini-project -p "test_*.py" -v
```
