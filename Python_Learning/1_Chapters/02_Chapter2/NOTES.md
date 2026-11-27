# Chapter 2: Variables, Data Types, Operators & Typecasting

## 1. Variables & Naming Rules
Python **dynamically typed** hai — type likhne ki zaroorat nahi:
```python
a = 10
name = "Aarav"
pi = 3.14
is_active = True
```
- Letters, digits, `_` allowed hain; digit se start nahi ho sakta.

## 2. Primary Data Types
- `int` (10, -5)
- `float` (3.14, -0.5)
- `str` ("hello")
- `bool` (`True`, `False`)
- `NoneType` (`None`)

## 3. Operators
- **Arithmetic:** `+`, `-`, `*`, `/` (always float!), `//` (floor division), `%` (modulo), `**` (power: `2 ** 3 == 8`).
- **Comparison:** `==`, `!=`, `>`, `<`, `>=`, `<=`.
- **Logical:** `and`, `or`, `not`.

## 4. `type()`, Typecasting & `input()`
- `input()` hamesha **`str`** return karta hai! Number chahiye toh `int(input(...))` ya `float(input(...))` use karein.
