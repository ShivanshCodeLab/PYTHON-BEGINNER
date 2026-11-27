# Chapter 11: Inheritance, Polymorphism & Operator Overloading

## 1. Inheritance Types
- **Single, Multilevel, Multiple:** `class Child(Parent1, Parent2):`
- **`super()`:** Parent class ke `__init__` ya methods ko call karne ke liye.

## 2. `@classmethod` & `@property`
- `@classmethod`: `cls` leta hai aur class attributes modify kar sakta hai.
- `@property` & `@name.setter`: Method ko attribute ki tarah access karne aur validation lagane ke liye.

## 3. Dunder / Operator Overloading
- `__add__(self, other)` (`+`), `__str__(self)` (`print(obj)`), `__len__(self)` (`len(obj)`), `__eq__(self, other)` (`==`).
