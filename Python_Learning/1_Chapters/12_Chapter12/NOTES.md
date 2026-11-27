# Chapter 12: Advanced Python 1 (Exceptions, Type Hints, Match-Case, Comprehensions)

## 1. Exception Handling (`try`, `except`, `else`, `finally`, `raise`)
- `try`: Risky code.
- `except ValueError as e:`: Specific error catch karein.
- `else`: Tabhi chalta hai jab koi error na aaye.
- `finally`: Hamesha chalta hai (cleanup ke liye).

## 2. Modern Features
- **Walrus Operator (`:=`):** Expression ke andar hi variable assign karna.
- **Type Hints:** `def add(a: int, b: int) -> int:`
- **`match-case` (Python 3.10+):** Powerful `switch` statement.
- **`enumerate()` & List/Dict Comprehensions:** `[x*x for x in range(5) if x % 2 == 0]`.
- **`if __name__ == "__main__":`:** Script directly run ho rahi hai ya import hui hai check karne ke liye.
