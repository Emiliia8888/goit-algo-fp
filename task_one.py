from LinkedList import LinkedList, Node

def reverse_linked_list(llist: LinkedList) -> None:
    prev = None
    current = llist.head

    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node

    llist.head = prev

def sort_linked_list(llist: LinkedList) -> None:
    #Insertion sort
    if not llist.head or not llist.head.next:
        return

    sorted_head: Node | None = None
    current = llist.head

    while current:
        next_node = current.next
        # Insert at beginning of sorted list
        if not sorted_head or current.data < sorted_head.data:
            current.next = sorted_head
            sorted_head = current
        else:
            # Find insertion point
            sorted_current = sorted_head
            while (sorted_current.next and sorted_current.next.data < current.data):
                sorted_current = sorted_current.next
            current.next = sorted_current.next
            sorted_current.next = current
        current = next_node
    llist.head = sorted_head


def merge_two_sorted_lists(l1: LinkedList, l2: LinkedList) -> LinkedList:

    temp_head = Node(0)
    tail = temp_head

    list1_node = l1.head
    list2_node = l2.head

    while list1_node and list2_node: # Until the end of either list
        if list1_node.data <= list2_node.data:
            tail.next = list1_node
            # Increment along List 1
            list1_node = list1_node.next
        else:
            tail.next = list2_node
            # Increment along List 2
            list2_node = list2_node.next
        tail = tail.next

    # Append remainder of whichever list isn't yet consumed
    tail.next = list1_node or list2_node

    merged = LinkedList()
    merged.head = temp_head.next
    return merged


if __name__ == "__main__":
    print("=== Reverse a Linked List ===")
    ll = LinkedList()
    for value in [1, 2, 3, 4, 5]:
        ll.insert_at_end(value)
    print("Original:", ll)
    reverse_linked_list(ll)
    print("Reversed:", ll)

    print("\n=== Sort a Linked List (Insertion Sort) ===")
    unsorted_ll = LinkedList()
    for value in [4, 1, 3, 2, 5]:
        unsorted_ll.insert_at_end(value)
    print("Before sorting:", unsorted_ll)
    sort_linked_list(unsorted_ll)
    print("After sorting:", unsorted_ll)

    print("\n=== Merge Two Sorted Linked Lists ===")
    l1 = LinkedList()
    l2 = LinkedList()
    for value in [1, 3, 5]:
        l1.insert_at_end(value)
    for value in [2, 4, 6]:
        l2.insert_at_end(value)
    print("List 1:", l1)
    print("List 2:", l2)
    print("Merged list:", merge_two_sorted_lists(l1, l2))
