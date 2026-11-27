# Chapter 5: Dictionaries & Sets

## 1. Dictionary (`{key: value}`)
- Key-value pairs store karta hai; keys **unique** aur **immutable** (e.g. `str`, `int`, `tuple`) honi chahiye.
- Lookup average time complexity: **`O(1)`**!
- `d.get("key", default)` use karein taaki missing key pe `KeyError` na aaye.
- Methods: `keys()`, `values()`, `items()`, `update()`, `pop()`.

## 2. Sets (`{1, 2, 3}`)
- Unordered collection of **unique** elements (duplicates automatically hat jaate hain).
- Empty set banane ke liye `set()` likhein (`{}` empty dict banata hai!).
- Operations: `add()`, `remove()`, `discard()`, `union()` (`|`), `intersection()` (`&`), `difference()` (`-`).
