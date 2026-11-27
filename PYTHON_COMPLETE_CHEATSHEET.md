# Python Complete Cheatsheet (One-Page Revision)

## 1. Data Types & Literals
- `int`: `10`, `float`: `3.14`, `str`: `"hello"`, `bool`: `True`/`False`, `NoneType`: `None`
- `list`: `[1, 2, 3]` (mutable), `tuple`: `(1, 2, 3)` (immutable), `set`: `{1, 2, 3}` (unique), `dict`: `{"a": 1}`

## 2. Slicing & f-strings
- `s[start : stop : step]` (`s[::-1]` reverses string/list)
- `f"{name} scored {marks:.2f}"`

## 3. Comprehensions
- List: `[x * x for x in range(10) if x % 2 == 0]`
- Dict: `{k: v * 2 for k, v in d.items()}`
- Set: `{ch.lower() for ch in text if ch.isalpha()}`

## 4. Essential Built-ins
- `len()`, `sum()`, `min()`, `max()`, `sorted()`, `enumerate()`, `zip()`, `any()`, `all()`, `isinstance()`

## 5. List, Dict & String Top Methods
- **List:** `append()`, `extend()`, `insert()`, `pop()`, `remove()`, `sort(key=..., reverse=True)`
- **Dict:** `get(k, default)`, `keys()`, `values()`, `items()`, `update()`, `pop(k)`
- **String:** `strip()`, `split()`, `join()`, `replace()`, `lower()`, `upper()`, `find()`, `startswith()`

## 6. Virtual Environment & pip
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate | Mac/Linux: source .venv/bin/activate
pip install <pkg>
pip freeze > requirements.txt
```
