import sys


# A single node in the linked list: holds a value and a link to the next node
class ListNode:
    def __init__(self, data):
        self.data = data
        self.next = None


# Reverse the list by flipping each arrow to point backwards, and return the new head
def reverse_list(head):
    prev = None
    curr = head

    while curr is not None:
        nxt = curr.next     # remember the rest of the list
        curr.next = prev    # flip this node's arrow to point backwards
        prev = curr         # move prev forward
        curr = nxt          # move curr forward

    # curr has walked off the end; prev is the old last node, now the head
    return prev


# Print every value in the list on one line
def print_list(head):
    while head is not None:
        print(head.data, end=" ")
        head = head.next
    print()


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

    # Reverse it and print the result
    head = reverse_list(head)
    print_list(head)


if __name__ == "__main__":
    main()
