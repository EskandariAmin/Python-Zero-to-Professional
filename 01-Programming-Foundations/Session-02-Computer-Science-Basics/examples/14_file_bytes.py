from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as directory:
    path = Path(directory) / 'sample.txt'
    path.write_text('سلام', encoding='utf-8')
    print(path.stat().st_size)
    print(path.read_bytes().hex())
    print(path.read_text(encoding='utf-8'))
