class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkList:
    def __init__(self):
        self.head = None

    # 1. Append a node at the end
    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    # 2. Print the list
    def display(self):
        curr = self.head
        while curr:
            print(curr.data, end="->")
            curr = curr.next

        # 3. Insert a node at a specific position

    def insert_at(self, prev_data, new_data):
        curr = self.head
        while curr:
            if prev_data == new_data:
                return
        new_data.next = curr.next
        curr.next = new_data

        curr = curr.next


# 4. Delete the last node
# 5. Search for an element
# 6. Find Minimum and Maximum node value
# 7. Count Even and Odd value nodes
# 8. Merge two lists
# 9. Reverse the list

ll = LinkList()
ll.append(10)
ll.append(20)
ll.append(30)
ll.display()
ll.insert_at(20, 25)
ll.display()