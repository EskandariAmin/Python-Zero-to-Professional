import importlib.util
import py_compile
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as directory:
    source = Path(directory) / "sample.py"
    source.write_text('raise RuntimeError("not executed")\n', encoding="utf-8")
    cache = Path(py_compile.compile(str(source), doraise=True))
    print(cache.parent.name)
    print(cache.name)
    print(cache.exists())
    print(cache == Path(importlib.util.cache_from_source(str(source))))
