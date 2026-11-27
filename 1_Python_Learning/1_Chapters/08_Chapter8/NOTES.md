# Chapter 8: Functions, Arguments & Recursion

## 1. Function Types & Arguments
- **Default Arguments:** `def greet(name="Guest"):`
- **Keyword Arguments:** `greet(name="Riya")`
- **`*args`:** Variable number of positional arguments (tuple).
- **`**kwargs`:** Variable number of keyword arguments (dict).
- **Multiple Return Values:** Python tuple return karta hai: `return min_v, max_v`.

## 2. Recursion
Function khud ko call karta hai with a base case. Python ki default recursion limit ~1000 hoti hai (`sys.getrecursionlimit()`).
