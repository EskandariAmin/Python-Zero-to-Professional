from copy import deepcopy


def validate_grade(grade):
    if type(grade) is not int:
        raise TypeError("integer grade required")
    if not 0 <= grade <= 20:
        raise ValueError("grade out of range")


def analyze(grades):
    if not isinstance(grades, list):
        raise TypeError("list required")
    if not grades:
        raise ValueError("empty grades")
    count = total = passed = 0
    for grade in grades:
        validate_grade(grade)
        count += 1
        total += grade
        if grade >= 10:
            passed += 1
    return count, total, passed


def update_snapshot(profile, grade):
    validate_grade(grade)
    result = deepcopy(profile)
    result["grades"].append(grade)
    return result


if __name__ == "__main__":
    print(analyze([9, 10, 20]))
