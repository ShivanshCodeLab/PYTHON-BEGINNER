data = [10, 20, 30, 40]
if (n := len(data)) > 3:
    print(f"List is long ({n} items)")

code = 404
match code:
    case 200:
        print("OK")
    case 404:
        print("Not Found")
    case _:
        print("Other status")
