"""Student profile and snapshot lab; no external dependencies."""
import argparse
from copy import deepcopy
import json


def make_profile(name: str, grades: list[int], city: str = "Unknown") -> dict:
    """Validate and own a new profile; never borrow the input grades list."""
    if not isinstance(name, str) or not isinstance(city, str):
        raise TypeError("name and city must be strings")
    if not name.strip() or not city.strip():
        raise ValueError("name and city must not be blank")
    if not isinstance(grades, list):
        raise TypeError("grades must be a list")
    if any(type(grade) is not int for grade in grades):
        raise TypeError("grades must be integers, excluding bool")
    if any(not 0 <= grade <= 20 for grade in grades):
        raise ValueError("grades must be between 0 and 20")
    return {"name": name.strip(), "grades": grades.copy(),
            "contact": {"city": city.strip()}}


def snapshot(profile: dict, mode: str = "deep") -> dict:
    """Choose an ownership strategy for a trusted profile from make_profile."""
    if mode == "alias":
        return profile
    if mode == "shallow":
        return profile.copy()
    if mode == "deep":
        return deepcopy(profile)
    raise ValueError("unknown snapshot mode")


def add_grade(profile: dict, grade: int) -> None:
    """Mutate the given profile deliberately after validating the new grade."""
    if type(grade) is not int:
        raise TypeError("grade must be an integer, excluding bool")
    if not 0 <= grade <= 20:
        raise ValueError("grade must be between 0 and 20")
    profile["grades"].append(grade)


def relationships(original: dict, other: dict) -> dict:
    """Return deterministic identity facts, never machine-specific ids."""
    return {"same_profile": original is other,
            "same_grades": original["grades"] is other["grades"],
            "same_contact": original["contact"] is other["contact"]}


def demonstrate(name: str, grades: list[int], grade: int, mode: str) -> dict:
    original = make_profile(name, grades)
    saved = snapshot(original, mode)
    relation = relationships(original, saved)
    add_grade(original, grade)
    return {"mode": mode, "relationships": relation,
            "original": original, "snapshot": saved}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", default="Ali")
    parser.add_argument("--grades", nargs="*", type=int, default=[15, 17])
    parser.add_argument("--add", type=int, default=20)
    parser.add_argument("--mode", choices=["alias", "shallow", "deep"], default="deep")
    args = parser.parse_args(argv)
    try:
        report = demonstrate(args.name, args.grades, args.add, args.mode)
    except (TypeError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
