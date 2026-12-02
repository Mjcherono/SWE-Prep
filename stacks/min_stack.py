# A stack that can also return its smallest value instantly (O(1)).
# Needs a class: the stack has to stay around between calls.
class MinStack:

    # Each entry stores (value, smallest value in the stack at that point)
    def __init__(self):
        self.stack = []

    # Push the value along with the smallest so far (this value, or the old smallest)
    def push(self, val):
        smallest = val if not self.stack else min(val, self.stack[-1][1])
        self.stack.append((val, smallest))

    # Remove the top. The entry below already knows the smallest without it.
    def pop(self):
        self.stack.pop()

    # The value on top
    def top(self):
        return self.stack[-1][0]

    # The smallest value, read straight off the top entry
    def get_min(self):
        return self.stack[-1][1]


s = MinStack()
s.push(5)
s.push(2)
s.push(7)
print(s.get_min())   # 2
s.pop()              # removes 7
print(s.get_min())   # 2
s.pop()              # removes 2
print(s.get_min())   # 5
print(s.top())       # 5
