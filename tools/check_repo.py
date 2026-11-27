"""Check local Markdown file links and initial syllabus structure.

This lightweight check does not validate web URLs, heading anchors, Mermaid,
or Markdown rendering. It ignores fenced code blocks.
"""
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md", "SYLLABUS.md", "ROADMAP.md", "COURSE-GUIDE.md",
    "REFERENCES.md", "PROJECTS.md", "GLOSSARY.md", "CONTRIBUTING.md",
    "CHANGELOG.md", "LICENSE-STATUS.md", "templates/SESSION-TEMPLATE.md",
)


def main():
    errors = [f"Missing: {name}" for name in REQUIRED if not (ROOT / name).is_file()]
    files = sorted(p for p in ROOT.rglob("*.md") if not any(
        part.startswith(".") or part in {"venv", "node_modules"}
        for part in p.relative_to(ROOT).parts
    ))
    for path in files:
        fenced = False
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith("```"):
                fenced = not fenced
                continue
            if fenced:
                continue
            for match in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", line):
                target = urlsplit(match.group(1).strip())
                if target.scheme or target.netloc or not target.path:
                    continue
                candidate = (path.parent / unquote(target.path)).resolve()
                if not candidate.exists():
                    errors.append(f"{path.relative_to(ROOT)}:{lineno}: missing {target.path}")
    syllabus = ROOT / "SYLLABUS.md"
    if syllabus.is_file():
        nums = [int(n) for n in re.findall(r"^\| (\d{2}) \|", syllabus.read_text(encoding="utf-8"), re.M)]
        if nums != list(range(1, 61)):
            errors.append("Expected 60 sequential syllabus rows (01–60).")
    if errors:
        print("\n".join(errors))
        return 1
    print(f"OK: {len(files)} Markdown files checked; 60 syllabus rows.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
