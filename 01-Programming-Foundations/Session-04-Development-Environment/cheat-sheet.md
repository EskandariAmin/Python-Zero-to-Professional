# خلاصه جلسه چهارم

[جزوه اصلی](README.md)

## انتخاب مفسر و محیط

| کار | فرمان |
| --- | --- |
| Windows، Python 3.14 | `py -3.14 --version` |
| Linux/macOS، Python 3.14 | `python3.14 --version` |
| مسیر مفسر | `python -c "import sys; print(sys.executable)"` |
| venv Windows | `py -3.14 -m venv .venv` |
| venv Linux/macOS | `python3.14 -m venv .venv` |
| PowerShell activation | `.\.venv\Scripts\Activate.ps1` |
| CMD activation | `.venv\Scripts\activate.bat` |
| Bash/zsh activation | `source .venv/bin/activate` |
| خروج از محیط فعال | `deactivate` |
| بررسی prefix | `python -c "import sys; print(sys.prefix != sys.base_prefix)"` |
| اجرای مستقیم venv | `.venv/bin/python` یا `.\.venv\Scripts\python.exe` |

## دستورات مشترک (داخل محیط درست)

```bash
python --version
python -m pip --version
python -m pip install requests
python -m pip show requests
python -m pip check
python -m pip list
python -m pip install ipykernel ruff
python -m ruff check .
python -m ruff format --check .
python -m unittest discover -s mini-project -v
```

## uv در پروژه مجزا

```bash
uv python install 3.14
uv init --python 3.14 uv-demo
cd uv-demo
uv python pin 3.14
uv add requests
uv add --dev ruff
uv run python main.py
uv sync --locked
```

## VS Code و Notebook

| کار | فرمان یا گزینه |
| --- | --- |
| باز کردن پوشه | `code .` یا Open Folder |
| انتخاب مفسر | Python: Select Interpreter |
| انتخاب Kernel | Select Kernel |
| شروع Debug | F5 |
| Step Over | F10 |
| Step Into | F11 |
| Step Out | Shift+F11 |
| اجرای تمیز Notebook | Restart Kernel and Run All |

## Git (در مخزن موجود)

```bash
git status
git remote -v
git diff
git add path/to/file
git diff --cached
git commit -m "Describe change"
git push
```

هیچ‌گاه venv، secret یا فایل حاوی token را commit نکنید. پیش از اصلاح مخرب یا حذف فایل، diff و مسیر را بررسی کنید. `git remote add origin` فقط برای origin جدید است.

## تشخیص سریع

`python -m pip` به مفسر انتخابی متصل است؛ PATH با sys.path متفاوت است؛ kernel ممکن است مستقل از terminal باشد؛ venv sandbox امنیتی نیست؛ freeze جای lockfile کامل را نمی‌گیرد؛ formatter جای تست نیست.
