class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    # 1. Append a node at the end
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    # 2. Print the list
    def print_list(self):
        curr = self.head
        while curr:
            print(curr.data, end=' ')
            curr = curr.next
        print()

    # 3. Insert a node at a specific position
    def insert_at(self, position, data):
        new_node = Node(data)
        if position == 0:
            new_node.next = self.head
            self.head = new_node
            return
        curr = self.head
        for i in range(position - 1):
            if curr is None:
                print("Position out of bounds")
                return
            curr = curr.next
        new_node.next = curr.next
        curr.next = new_node

    # 4. Delete the last node
    def delete_last(self):
        if not self.head:
            print("List is empty")
            return
        if not self.head.next:
            self.head = None
            return
        temp = self.head
        while temp.next.next:
            temp = temp.next
        temp.next = None

    # 5. Search for an element
    def search(self, key):
        curr = self.head
        position = 0
        while curr:
            if curr.data == key:
                return position
            curr = curr.next
            position += 1
        return -1

    # 6. Find Minimum and Maximum node value
    def min_max(self):
        if not self.head:
            return None, None
        min_val = self.head.data
        max_val = self.head.data
        curr = self.head
        while curr:
            if curr.data < min_val:
                min_val = curr.data
            if curr.data > max_val:
                max_val = curr.data
            curr = curr.next
        return min_val, max_val

    # 7. Count Even and Odd value nodes
    def count_even_odd(self):
        even = odd = 0
        curr = self.head
        while curr:
            if curr.data % 2 == 0:
                even += 1
            else:
                odd += 1
            curr = curr.next
        return even, odd

    # 8. Merge two lists
    def merge(self, other_list):
        if not self.head:  # If self is empty
            self.head = other_list.head
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = other_list.head

    # 9. Reverse the list
    def reverse(self):
        prev = None
        curr = self.head
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        self.head = prev

# ======= Sample usage =======

llist = SinglyLinkedList()
llist.append(3)
llist.append(7)
llist.append(1)
llist.append(8)
# print("Original list:")

# llist.print_list()

# print("Insert 5 at position 2:")
# llist.insert_at(2, 5)
# llist.print_list()
#
# print("Delete last node:")
# llist.delete_last()
# llist.print_list()
#
# print("Search for value 7:", llist.search(7))
# print("Search for value 100:", llist.search(100))
#
# print("Min and Max values:", llist.min_max())
#
# even, odd = llist.count_even_odd()
# print("Even count:", even, "Odd count:", odd)

#     # Merge with another list
# llist2 = SinglyLinkedList()
# llist2.append(12)
# llist2.append(15)
# print("Merging another list [12, 15]:")
# llist.merge(llist2)
# llist.print_list()

print("Reverse the list:")
llist.reverse()
llist.print_list()
