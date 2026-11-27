from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as directory:
    path = Path(directory) / "message.txt"
    path.write_text("سلام", encoding="utf-8")
    print("Text:", path.read_text(encoding="utf-8"))
    print("Bytes:", len(path.read_bytes()))
print("Temporary directory cleaned")
