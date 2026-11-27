"""آزمون مرزی — Session 03."""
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
