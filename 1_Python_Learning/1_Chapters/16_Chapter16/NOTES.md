# Chapter 16: Regular Expressions (`re` module)

Text mein patterns search, validate, aur replace karne ke liye `re` module use hota hai:
- `re.search(pattern, text)`: First match dhoondhta hai.
- `re.findall(pattern, text)`: Sabhi matches ki list deta hai.
- `re.sub(pattern, repl, text)`: Pattern ko replace karta hai.
- Common tokens: `\d` (digit), `\w` (word char), `+` (1 or more), `*` (0 or more), `^` (start), `$` (end).
