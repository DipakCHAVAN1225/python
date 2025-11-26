class Stack:
    def __init__(self):
        self.items = []

    # 1. Push an element onto the stack
    def push(self, item):
        self.items.append(item)

    # 2. Pop an element from the stack
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        else:
            print("Stack is empty")
            return None

    # 3. Peek the top element
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            print("Stack is empty")
            return None

    # 4. Reverse the stack
    def reverse(self):
        self.items.reverse()

    def is_empty(self):
        return len(self.items) == 0

    def display(self):
        print(self.items)

# ======= Sample usage =======
print("Push an element onto the stack")
stack = Stack()
stack.push(10)
stack.push(20)
stack.push(30)
print("Stack after pushes:")
stack.display()
