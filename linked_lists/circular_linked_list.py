# A single node in the linked list: holds a value and a link to the next node
class ListNode:
    def __init__(self, data):
        self.data = data
        self.next = None


# Print a circular list: stop when we arrive back at the head
def print_circular(head):
    if head is None:
        return
    current = head
    while True:
        print(current.data, end=" ")
        current = current.next
        if current is head:
            break
    print()


# Return True if the list has a loop, False if it ends at None (Floyd's cycle detection)
def has_cycle(head):
    # Both start at the head: slow moves 1 step at a time, fast moves 2
    slow = head
    fast = head

    # Same condition as get_middle: stop if fast can't take 2 more steps
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

        # Fast has lapped slow: they can only meet if they're going round a loop
        if fast is slow:
            return True

    # Fast reached the end of the list, so there's no loop
    return False


# Test 1: circular list 10 -> 20 -> 30 -> back to 10
first = ListNode(10)
first.next = ListNode(20)
first.next.next = ListNode(30)
first.next.next.next = first
print_circular(first)        # 10 20 30
print(has_cycle(first))      # True

# Test 2: normal list 1 -> 2 -> 3 -> None
a = ListNode(1)
a.next = ListNode(2)
a.next.next = ListNode(3)
print(has_cycle(a))          # False

# Test 3: loop that does not go back to the head: 1 -> 2 -> 3 -> 4 -> back to 2
b = ListNode(1)
b.next = ListNode(2)
b.next.next = ListNode(3)
b.next.next.next = ListNode(4)
b.next.next.next.next = b.next
print(has_cycle(b))          # True

# Test 4: single node, no loop
print(has_cycle(ListNode(7)))  # False

# Test 5: empty list
print(has_cycle(None))       # False
