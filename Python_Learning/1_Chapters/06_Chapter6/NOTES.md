# Chapter 6: Conditional Expressions (`if`, `elif`, `else`)

## 1. Syntax
```python
if condition1:
    ...
elif condition2:
    ...
else:
    ...
```
- Python mein **Truthy / Falsy** values: `0`, `0.0`, `""`, `[]`, `{}`, `set()`, `None`, `False` sab **Falsy** hain. Baaki sab **Truthy**!
- Membership check: `if "a" in "apple":`
- Identity check: `if x is None:`
- One-line ternary: `status = "Pass" if marks >= 40 else "Fail"`
