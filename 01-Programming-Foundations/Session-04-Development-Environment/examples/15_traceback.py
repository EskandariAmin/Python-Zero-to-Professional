from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as directory:
    try:
        (Path(directory) / "missing.txt").read_text(encoding="utf-8")
    except FileNotFoundError as error:
        print(type(error).__name__)
        print("The requested file does not exist.")
