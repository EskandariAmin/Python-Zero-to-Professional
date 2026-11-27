"""شمارش مشروط — Session 03."""
scores = [9, 10, 20, 4, 10]
passed = 0
for score in scores:
    if score >= 10:
        passed += 1
failed = len(scores) - passed
print(passed, failed)
