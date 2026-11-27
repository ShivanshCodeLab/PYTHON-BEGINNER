# Chapter 9: File I/O (`open`, `with`, Modes)

## 1. Best Practice: `with` Statement
`with open("file.txt", "r") as f:` automatically file close kar deta hai, chahe error hi kyun na aaye!

## 2. Modes
- `"r"` Read, `"w"` Write (overwrite), `"a"` Append, `"r+"` Read & Write, `"rb"`/`"wb"` Binary.
- Methods: `f.read()`, `f.readline()`, `f.readlines()`, `f.write()`, `f.writelines()`.
