from collections import deque

class Queue:
    def __init__(self):
        self.items = deque()

    def is_empty(self):
        return len(self.items) == 0

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.popleft()
        else:
            return None

    def peek(self):
        if not self.is_empty():
            return self.items[0]
        else:
            return None

    def size(self):
        return len(self.items)

    def clear(self):
        self.items.clear()

# Example usage:
q = Queue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
print("Original queue:", list(q.items))
q.dequeue()
print("Queue after dequeue:", list(q.items))
peek_result = q.peek()
print("Peek result:", peek_result)

# Printing the result of size() method
size_result = q.size()
print("Size of the queue:", size_result)
q.clear()
print("Queue after clearing:", list(q.items))


x=[1,2,3,5]
print("length of the x Q is",len(x))
x.append(6)
print(x)
x.pop()
print(x)
x.clear()
print(x)

