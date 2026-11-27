"""تصمیم‌گیری و مرز قبولی — Session 03."""
score = 10
if type(score) is not int or not 0 <= score <= 20:
    print("Invalid")
elif score >= 10:
    print("Pass")
else:
    print("Fail")
