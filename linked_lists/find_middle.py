import sys


# A single node in the linked list: holds a value and a link to the next node
class ListNode:
    def __init__(self, data):
        self.data = data
        self.next = None


# Find the middle node with two pointers: slow moves 1 step, fast moves 2.
# When fast reaches the end, slow is at the middle.
def get_middle(head):
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow.data


def main():
    # Read n, then the n values that follow
    tokens = sys.stdin.read().split()
    n = int(tokens[0])
    values = list(map(int, tokens[1:n + 1]))

    # Build the list: create the head, then attach each value to the tail
    head = ListNode(values[0])
    temp = head
    for value in values[1:]:
        temp.next = ListNode(value)
        temp = temp.next

    # Print the middle value
    print(get_middle(head))


if __name__ == "__main__":
    main()
