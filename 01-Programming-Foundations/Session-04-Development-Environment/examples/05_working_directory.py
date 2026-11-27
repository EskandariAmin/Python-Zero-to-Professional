from pathlib import Path

print("CWD:", Path.cwd())
print("Script directory:", Path(__file__).resolve().parent)
print("Script exists:", Path(__file__).is_file())
