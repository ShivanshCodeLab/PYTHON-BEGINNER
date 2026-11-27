# Question: Build a custom context manager using __enter__ and __exit__.
class ManagedTag:
    def __init__(self, tag):
        self.tag = tag

    def __enter__(self):
        print(f"<{self.tag}>")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"</{self.tag}>")

with ManagedTag("section"):
    print("Inside section")
