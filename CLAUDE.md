# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A personal "Learning With Python" notebook, not an application. Each `.py` file is a standalone, top-level script that demonstrates one concept with `print(...)` calls and inline comments showing the expected output (e.g. `print(round(5.5)) # 6`). There is no build system, no dependency manifest, no test suite and no linter config. Keep it that way unless asked.

## Running code

Uses a local virtualenv at `.venv` (PyCharm project, Windows). Run a single script directly:

```powershell
.\.venv\Scripts\python.exe String\_01_Basic.py
```

Scripts are self-contained and have no cross-imports, so run them from the repo root or their own folder. `.ipynb` files (e.g. `Data_Types/DataType_impl.ipynb`) open in Jupyter/PyCharm.

## Layout and conventions

Top-level folders are topics: `Basic/` (conditionals, loops), `Data_Types/`, `Formatted_Print/`, `Function/`, `String/`. Within a topic:

- Files are numbered in learning order, with inconsistent prefixes (`_01_`, `__01_`, `__02__`). Follow the prefix style of the folder you are adding to and continue its numbering.
- `_tiny_Projects/` subfolders hold small exercises that combine the topic's concepts (e.g. `String/_tiny_Projects/Resturent_menu.py`).
- Packages have `__init__.py`, but nothing imports across them. They exist only because PyCharm creates them.
- Folder and file names contain typos (`Crad_payment_receipt.py`, `Resturent_menu.py`, `__09_variable_kargs_fun.py`). Don't rename them without being asked.

Style when adding examples: plain procedural code, short comments explaining the behavior and result. Match the existing teaching style rather than adding abstractions, type hints or functions-wrapping-main.

## Gotchas

- `Function/Math/math_func.py` starts with a stray auto-imported `from pygments.styles import default`. It is unused and only works if pygments is installed in `.venv`.
- A folder named `Function/Math/` or `String/` is a local package, so avoid naming new files after stdlib modules (`math.py`, `string.py`), which would shadow them.
