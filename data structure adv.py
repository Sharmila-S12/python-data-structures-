# data structure -linear((static ds-array),dynamic-queue,linkedlist),nonlinear(tree ds,graph)
class Stack:
    def __init__(self):
        self.items = []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        else:
            raise IndexError("Stack is empty")
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            return ("Stack is empty")
    def is_empty(self):
        return len(self.items) == 0
    def size(self):
        return len(self.items)
    def _str_(self):
        return str(self.items)
stack = Stack()
stack.push(1)
stack.push(2)
stack.push(3)
print(stack)
# Pop elements from the stack
print(stack.pop())
print(stack.pop())
print(stack.pop())
print(stack.peek())
print(stack)
print(stack.is_empty())
try:
    stack.pop()
except IndexError as e:
    print(e)

#queue
class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        else:
            return "Queue is empty"

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def print_queue(self):
        print(self.items)

    def peek(self):
        return self.items[0]


q = Queue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
q.print_queue()
print(q.peek())
print(q.dequeue())
q.print_queue()
print("size is ", q.size())

#valid parenthesis
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        else:
            raise IndexError("Stack is empty")

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            raise IndexError("Stack is empty")

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def _str_(self):
        return str(self.items)


stack = Stack()
ip = "([]])"
for x in ip:  # "([]])"
    if (x == '(' or x == '{' or x == '['):
        stack.push(x)  # ( ]
    else:  # ( ] )
        if (
                (x == '}' and stack.peek() == '{') or
                (x == ']' and stack.peek() == '[') or
                (x == ')' and stack.peek() == '(')):
            stack.pop()
        else:
            stack.push(x)

print(stack)
print(stack.is_empty())
#linked list













