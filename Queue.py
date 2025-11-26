class LinearQueue:
    def __init__(self):
        self.queue = []

    # 1. Enqueue an element
    def enqueue(self, item):
        self.queue.append(item)

    # 2. Dequeue an element
    def dequeue(self):
        if not self.is_empty():
            return self.queue.pop(0)
        else:
            print("Queue is empty")
            return None

    # 3. Peek the front element
    def peek(self):
        if not self.is_empty():
            return self.queue[0]
        else:
            print("Queue is empty")
            return None

    def is_empty(self):
        return len(self.queue) == 0

    # 4. Reverse the queue using a stack
    def reverse(self):
        stack = []
        while not self.is_empty():
            stack.append(self.dequeue())
        while stack:
            self.enqueue(stack.pop())

    def display(self):
        print(self.queue)

# ======= Sample usage =======

q = LinearQueue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
print("Queue after enqueues:")
q.display()

print("Dequeue:", q.dequeue())
print("Queue after dequeue:")
q.display()

print("Peek:", q.peek())

q.enqueue(4)
q.enqueue(5)
print("Queue before reverse:")
q.display()

q.reverse()
print("Queue after reverse:")
q.display()
