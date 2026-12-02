# A single node in the linked list: holds a value and a link to the next node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Add a value to the end of the list and return the head
def insert_at_tail(head, val):
    n = Node(val)

    # Empty list: the new node becomes the head
    if head is None:
        return n

    # Walk to the last node, then attach the new node after it
    temp = head
    while temp.next is not None:
        temp = temp.next
    temp.next = n
    return head


# Print every value in the list on one line
def display(head):
    temp = head
    while temp is not None:
        print(temp.data, end=" ")
        temp = temp.next
    print()


# Insert a value into a sorted list so it stays sorted, and return the head
def insert_in_sorted_linked_list(head, data):
    new_node = Node(data)

    # Empty list, or the new value is smaller than the first: put it at the front
    if head is None or data < head.data:
        new_node.next = head
        return new_node

    # Walk until the next node is not smaller than the new value
    temp = head
    while temp.next is not None and temp.next.data < data:
        temp = temp.next

    # Slot the new node in between temp and temp.next
    new_node.next = temp.next
    temp.next = new_node
    return head


def main():
    # Build the starting list: 25 36 47 58 69 80
    head = None
    for val in [25, 36, 47, 58, 69, 80]:
        head = insert_at_tail(head, val)
    display(head)

    # Insert new values: each one lands in its sorted position
    head = insert_in_sorted_linked_list(head, 19)
    display(head)
    head = insert_in_sorted_linked_list(head, 100)
    display(head)
    head = insert_in_sorted_linked_list(head, 5)
    display(head)


if __name__ == "__main__":
    main()
