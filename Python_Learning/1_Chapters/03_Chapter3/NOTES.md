# Chapter 3: Strings, Slicing & String Methods

## 1. Strings Are Immutable
Python mein string ek baar banne ke baad directly modify nahi ho sakti (`s[0] = 'X'` error dega).

## 2. Indexing & Slicing
```python
s = "Python"
```
- Positive index: `0` se `len(s)-1` (`s[0] == 'P'`)
- Negative index: `-1` last char hota hai (`s[-1] == 'n'`)
- **Slicing:** `s[start : stop : step]` (`stop` excluded hota hai)
- **Reverse string:** `s[::-1]`

## 3. Important String Methods & f-strings
- `len(s)`, `s.lower()`, `s.upper()`, `s.strip()`, `s.replace(old, new)`, `s.split()`, `s.find()`, `s.startswith()`, `s.isdigit()`.
- **f-strings (Best way to format):** `f"Hello {name}, score: {score:.2f}"`.
