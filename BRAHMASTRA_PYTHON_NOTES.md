# BRAHMASTRA: Complete Python Master Guide (Zero to Interview-Ready)

> **Ek hi file jo poore Python language, memory model, OOP, Pythonic idioms, Top 25 Interview Q&A, aur Top 10 Output Traps ko cover karti hai.**

---

## Part 1: Python Complete Map (18 Chapters in 5 Minutes)

| Phase | Chapters | Core Concepts |
|---|---|---|
| **1. Foundation** | Ch 1 – 5 | `pip`/modules, variables, operators, strings/slicing, lists, tuples, dicts, sets |
| **2. Control & Modularity** | Ch 6 – 9 | `if/elif/else`, `for`/`while`/`for-else`, functions, `*args`/`**kwargs`, recursion, `with open()` |
| **3. OOP Mastery** | Ch 10 – 11 | Classes, `__init__`, `self`, inheritance, `super()`, `@property`, dunder/operator overloading |
| **4. Modern & Functional** | Ch 12 – 14 | `try/except/finally`, comprehensions, walrus `:=`, `match-case`, `lambda`/`map`/`filter`, decorators, generators |
| **5. Stdlib, DSA & Testing** | Ch 15 – 18 | `json`, `pathlib`, `collections`, `re` regex, `deque`, `heapq`, Linked List/BST, `@dataclass`, `unittest` |

---

## Part 2: Python Memory Model (Mutable vs Immutable)

- **Immutable (Change nahi ho sakte):** `int`, `float`, `bool`, `str`, `tuple`, `frozenset`.
  Jab aap `x = x + 1` ya `s = s + "a"` karte hain, naya object memory mein banta hai.
- **Mutable (In-place change ho sakte hain):** `list`, `dict`, `set`, custom objects.

### Shallow Copy vs Deep Copy
- `b = a` -> Same object reference (ek badla toh doosra bhi badlega!).
- `b = a.copy()` -> **Shallow copy** (outer list nayi banti hai, par andar ke nested lists abhi bhi shared hote hain).
- `copy.deepcopy(a)` -> **Deep copy** (poora nested structure alag copy hota hai).

---

## Part 3: Top 25 Python Interview Questions & Crisp Answers

1. **Q: `list` vs `tuple`?**
   `list` mutable hai (slow, zyada memory); `tuple` immutable hai (faster, hashable so dict key ban sakta hai).
2. **Q: `is` vs `==`?**
   `==` **value equality** check karta hai; `is` **memory identity** (`id(a) == id(b)`) check karta hai (`None` ke liye hamesha `x is None` use karein).
3. **Q: `*args` vs `**kwargs`?**
   `*args` variable positional arguments ko `tuple` mein leta hai; `**kwargs` variable keyword arguments ko `dict` mein leta hai.
4. **Q: Decorator kya hota hai?**
   Ek higher-order function jo doosre function ko wrap karke bina uska source code badle extra behavior (logging, timing, auth) add karta hai.
5. **Q: Generator (`yield`) vs Normal Function (`return`)?**
   `return` poora result memory mein banata hai; `yield` lazy evaluation karta hai aur ek waqt pe ek value deta hai (`O(1)` memory).
6. **Q: `deepcopy` vs `copy`?**
   `copy.copy()` sirf top-level container copy karta hai; `copy.deepcopy()` nested objects ko bhi recursively copy karta hai.
7. **Q: Mutable Default Argument Trap kya hai?**
   `def f(a=[]):` mein `[]` sirf **ek baar** function define hote waqt banta hai, har call pe nahi! Hamesha `def f(a=None): a = a or []` likhein.
8. **Q: Python mein GIL (Global Interpreter Lock) kya hai?**
   CPython mein ek mutex jo ek waqt par sirf ek thread ko Python bytecode execute karne deta hai (CPU-bound tasks ke liye `multiprocessing` use hota hai, I/O-bound ke liye `threading`/`asyncio`).
9. **Q: `@staticmethod` vs `@classmethod`?**
   `@staticmethod` ko na `self` chahiye na `cls` (normal utility function inside class). `@classmethod` ko `cls` milta hai aur yeh class state ya factory constructors bana sakta hai.
10. **Q: `__init__` vs `__new__`?**
    `__new__` object ko memory mein **create** karta hai; `__init__` bane hue object ko **initialize** karta hai.
11. **Q: `list.sort()` vs `sorted()`?**
    `list.sort()` list ko in-place sort karta hai aur `None` return karta hai. `sorted(iterable)` nayi sorted list return karta hai aur har iterable par chalta hai.
12. **Q: Dictionary lookup `O(1)` kaise hota hai?**
    Python `dict` hash table par based hai (`hash(key)`).
13. **Q: Set mein `list` kyun nahi daal sakte?**
    Set elements **hashable** (immutable) hone chahiye; `list` mutable aur unhashable hai.
14. **Q: `with` statement (Context Manager) kyun use karte hain?**
    Resources (files, DB connections, locks) ko automatically clean/close karne ke liye (`__enter__` & `__exit__`), chahe exception aaye.
15. **Q: `break`, `continue`, `pass` mein kya difference hai?**
    `break` loop todta hai, `continue` next iteration par jata hai, `pass` kuch nahi karta (empty syntax placeholder).
16. **Q: `range()` vs `xrange()`?**
    Python 3 mein sirf `range()` hai jo lazy sequence object return karta hai (memory-efficient).
17. **Q: Lambda function kya hai?**
    Single-expression anonymous function (`lambda x: x * 2`), mostly `map`, `filter`, `sorted(key=...)` ke saath use hota hai.
18. **Q: `try-except-else-finally` mein `else` kab chalta hai?**
    `else` tabhi chalta hai jab `try` block mein koi exception na aaye; `finally` hamesha chalta hai.
19. **Q: `__name__ == "__main__"` ka kya matlab hai?**
    Check karta hai ki file directly run ho rahi hai (True) ya kisi aur file mein `import` hui hai (False).
20. **Q: `collections.deque` vs `list` for Queue?**
    `list.pop(0)` `O(n)` hai kyunki saare elements shift hote hain; `deque.popleft()` `O(1)` hai.

---

## Part 4: Top 10 Output-Prediction Traps (Interview Favorites)

1. **`print(type({}))`** -> `<class 'dict'>` (empty set ke liye `set()` likhna padta hai!).
2. **`print(bool([]), bool("False"))`** -> `False True` (non-empty string `"False"` Truthy hoti hai!).
3. **`a = [1, 2]; b = a; b.append(3); print(a)`** -> `[1, 2, 3]` (dono same list ko point kar rahe hain).
4. **`print(0.1 + 0.2 == 0.3)`** -> `False` (IEEE 754 floating-point precision: `0.30000000000000004`).
5. **`def f(x, lst=[]): lst.append(x); return lst`** -> `f(1)` gives `[1]`, `f(2)` gives `[1, 2]`!
6. **`print((5))` vs `print((5,))`** -> `<class 'int'>` vs `<class 'tuple'>`.
7. **`x = "abc"; x[0] = "z"`** -> `TypeError` (strings immutable hain).
8. **`print({True: "yes", 1: "no"})`** -> `{True: 'no'}` (`True == 1` aur `hash(True) == hash(1)`!).
9. **`for i in range(3): pass` -> `print(i)`** -> `2` (Python mein loop variable leak hota hai function scope mein).
10. **`print([1, 2, 3] * 2)`** -> `[1, 2, 3, 1, 2, 3]`, par `[[0]*2]*3` mein teeno inner lists **same reference** share karti hain!

---

## Part 5: Python Data Structure Time Complexity

| Structure | Access / Index | Search (`in`) | Insert / Append | Delete |
|---|---|---|---|---|
| `list` | `O(1)` | `O(n)` | `O(1)` end, `O(n)` start | `O(n)` |
| `dict` | `O(1)` avg | `O(1)` avg | `O(1)` avg | `O(1)` avg |
| `set` | N/A | `O(1)` avg | `O(1)` avg | `O(1)` avg |
| `deque` | `O(n)` | `O(n)` | `O(1)` both ends | `O(1)` both ends |
| `heapq` | `O(1)` min | `O(n)` | `O(log n)` | `O(log n)` |
