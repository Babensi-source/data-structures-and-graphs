# A head-and-tail implementation of a deque


# Each node is an instance of class Node
class Node:
    def __init__(self, value, next):
        self.value = value
        self.nxt = next


class Deque:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # Add element n as last entry in deque
    def add_last(self, n):
        new = Node(n, None)
        if self.head is None:  # Empty queue
            self.head = new
            self.tail = new
        else:
            self.tail.nxt = new
            self.tail = new
        self.size += 1

    # Enque = Add Last
    def enque(self, n):
        self.add_last(n)

    # Returns a string representation of the current deque content
    def __str__(self):
        s = "{ "
        node = self.head
        while node is not None:
            s += str(node.value) + " "
            node = node.nxt
        s += "}"
        return s

    # True if deque empty
    def is_empty(self):
        return self.size == 0

    # Add element n as first entry in deque
    def add_first(self, n):
        new = Node(n, None)
        if self.head is None:  # Empty queue
            self.head = new
            self.tail = new
        else:
            new.nxt = self.head
            self.head = new
        self.size += 1

    # Returns (without removing) the last entry in the deque.
    # Raises IndexError when accessing empty deque.
    def get_last(self):
        if self.size < 1:
            raise IndexError("You can't access an empty queue")
        return self.tail.value

    # Returns (without removing) the first entry in the deque
    # Raises IndexError when accessing empty deque.
    def get_first(self):
        if self.size < 1:
            raise IndexError("You can't access an empty queue")
        return self.head.value

    # Removes and returns the first entry in the deque.
    # Raises IndexError when accessing empty deque.
    # The case size = 1 requires special handling
    def remove_first(self):
        if self.size < 1:
            raise IndexError("You can't remove from an empty queue")
        value = self.head.value
        self.head = self.head.nxt
        self.size -= 1
        return value

    # Same as remove_first
    def dequeue(self):
        return self.remove_first()

    # Removes and returns the last entry in the deque.
    # Raises IndexError when accessing empty deque.
    # The case size = 1 requires special handling
    def remove_last(self):
        if self.size < 1:
            raise IndexError("You can't remove from an empty queue")
        value = self.tail.value
        if self.size == 1:  # last node
            self.head = None
            self.tail = None
        else:
            current = self.head
            for _ in range(self.size - 2):
                current = current.nxt
            current.nxt = None  # remove last
            self.tail = current  # move tail
        self.size -= 1
        return value

    # Returns an iterator over the deque
    # allowing for simple iteration over all elements
    def __iter__(self):
        return DequeIter(self.head)


# internal Iter-class
class DequeIter:
    def __init__(self, head):
        self.next = head

    def __next__(self):
        if not self.next:
            raise StopIteration
        else:
            value = self.next.value
            self.next = self.next.nxt
            return value
