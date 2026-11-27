def greet(name="User"):
    return f"Hello, {name}!"

def total_sum(*args):
    return sum(args)

def show_profile(**kwargs):
    for k, v in kwargs.items():
        print(f"{k}: {v}")

print(greet("Aman"))
print("Sum:", total_sum(10, 20, 30, 40))
show_profile(name="Neha", role="Developer")
