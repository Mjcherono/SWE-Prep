# A single node in the linked list: holds a value and a link to the next node
class ListNode:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


# Merge two sorted linked lists into one sorted list, reusing the existing nodes
def merge_two_lists(a, b):
    # A dummy node to build on, so the first real node needs no special case
    dummy = ListNode(0)
    tail = dummy

    # Attach whichever front node is smaller, then move along that list
    while a is not None and b is not None:
        if a.data <= b.data:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next

    # One list is used up: attach the rest of the other one
    tail.next = a if a is not None else b

    # The real list starts after the dummy
    return dummy.next


# Helpers for the tests: build a list from Python values, and turn one back into a Python list
def build(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(head):
    out = []
    while head is not None:
        out.append(head.data)
        head = head.next
    return out


print(to_list(merge_two_lists(build([1, 2, 4]), build([1, 3, 4]))))   # [1, 1, 2, 3, 4, 4]
print(to_list(merge_two_lists(build([]), build([0]))))                # [0]
print(to_list(merge_two_lists(build([]), build([]))))                 # []
