import shutil

for name in ("python", "python3", "git", "uv"):
    print(name, "->", shutil.which(name))
