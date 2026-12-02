# Are the brackets in s correctly opened and closed? e.g. "([]{})" yes, "(]" no
def is_valid(s):
    # Each closing bracket and the opening bracket it must match
    pairs = {")": "(", "]": "[", "}": "{"}

    # Opening brackets still waiting to be closed; the most recent one is on top
    stack = []

    for ch in s:
        # Closing bracket: it must match the most recent unclosed opening bracket
        if ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()

        # Opening bracket: wait for its partner
        else:
            stack.append(ch)

    # Valid only if every opening bracket was closed
    return not stack


print(is_valid("()[]{}"))   # True
print(is_valid("([]{})"))   # True
print(is_valid("(]"))       # False  wrong type
print(is_valid("([)]"))     # False  closed in the wrong order
print(is_valid("(("))       # False  never closed
print(is_valid(")"))        # False  nothing to close
