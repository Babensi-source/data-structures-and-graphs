class Stack:
    def __init__(self):
        # Initialize an empty list to store stack elements
        self.items = []

    # Add an item to the top of the stack O(1)
    def push(self, item):
        self.items.append(item)

    # Remove and return the top item from the stack
    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self.items.pop()

    # Return the top item without removing it
    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self.items[-1]

    # Check if the stack is empty
    def is_empty(self):
        return len(self.items) == 0

    # Return the number of items in the stack
    def size(self):
        return len(self.items)
