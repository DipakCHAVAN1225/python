class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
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
        new_node.prev = last

    # 2. Print the list
    def print_list(self):
        curr = self.head
        while curr:
            print(curr.data, end=' ')
            curr = curr.next
        print()

    # 3. Insert a node at the beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        if self.head:
            self.head.prev = new_node
        self.head = new_node

    # 4. Delete a node at a specific position
    def delete_at_position(self, position):
        if not self.head:
            print("List is empty")
            return
        curr = self.head
        if position == 0:
            self.head = curr.next
            if self.head:
                self.head.prev = None
            return
        for i in range(position):
            curr = curr.next
            if not curr:
                print("Position out of bounds")
                return
        if curr.next:
            curr.next.prev = curr.prev
        if curr.prev:
            curr.prev.next = curr.next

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

    # 6. Count total nodes
    def count_nodes(self):
        count = 0
        curr = self.head
        while curr:
            count += 1
            curr = curr.next
        return count

    # 7. Delete middle node
    def delete_middle(self):
        count = self.count_nodes()
        if count == 0:
            print("List is empty")
            return
        mid = count // 2
        self.delete_at_position(mid)

    # 8. Reverse the list
    def reverse(self):
        curr = self.head
        temp = None
        while curr:
            temp = curr.prev
            curr.prev = curr.next
            curr.next = temp
            curr = curr.prev
        if temp:
            self.head = temp.prev

# ======= Sample usage =======
print("Append a node at the end of the list.")
dll = DoublyLinkedList()
dll.append(10)
dll.append(20)
dll.append(30)
dll.print_list()

print("Insert a node at the beginning of the list.")
dll.insert_at_beginning(5)
dll.print_list()

print("Delete a node at a specific position.")
dll.delete_at_position(2)
dll.print_list()

print("Search for an element in the list.")
print("Search for 20:", dll.search(20))

print("Total nodes:", dll.count_nodes())

print("Delete middle:")
dll.delete_middle()
dll.print_list()

print("Reverse the list:")
dll.reverse()
dll.print_list()
