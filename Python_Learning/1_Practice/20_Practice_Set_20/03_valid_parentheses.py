# Question: Check if a string of brackets (), {}, [] is valid using a stack.
def is_valid(s):
    pairs = {")": "(", "}": "{", "]": "["}
    stack = []
    for ch in s:
        if ch in "({[":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return len(stack) == 0

print(is_valid("{[()]}"), is_valid("{[(])}"))
