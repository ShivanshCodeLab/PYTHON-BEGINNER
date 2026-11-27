# Chapter 13: Advanced Python 2 (venv, lambda, map, filter, reduce)

## 1. Virtual Environments (`venv`)
Har project ke packages alag rakhne ke liye:
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Mac/Linux: source .venv/bin/activate
pip freeze > requirements.txt
pip install -r requirements.txt
```

## 2. Functional Tools
- **`lambda`:** One-line anonymous function: `sq = lambda x: x * x`.
- **`map(fn, iter)`:** Har element par function apply karta hai.
- **`filter(fn, iter)`:** Sirf `True` return karne wale elements rakhta hai.
- **`functools.reduce(fn, iter)`:** Sabhi elements ko combine karke single value banata hai.
- **`join()`:** `", ".join(["a", "b", "c"])` -> `"a, b, c"`.
