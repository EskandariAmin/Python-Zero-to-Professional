from importlib.metadata import PackageNotFoundError, version

for name in ("pip", "ruff", "ipykernel"):
    try:
        print(name, version(name))
    except PackageNotFoundError:
        print(name, "not installed")
