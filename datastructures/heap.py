# 1-based min-heap (array[0] is unused)


class Heap:
    # Create an empty heap
    def __init__(self):
        self.array = [None]

    # String representation
    def __str__(self):
        return "[" + ", ".join(str(x) for x in self.array[1:]) + "]"

    # Number of elements
    def get_size(self):
        return len(self.array) - 1

    # True if empty
    def is_empty(self):
        return self.get_size() == 0

    # Look at the smallest element
    def peek(self):
        if self.is_empty():
            return None
        return self.array[1]

    # Add an element
    def add(self, elem):
        self.array.append(elem)
        self._up(self.get_size())

    # Remove and return the smallest element
    def pull_high(self):
        if self.is_empty():
            return None
        top = self.array[1]
        last = self.array.pop()
        if not self.is_empty():
            self.array[1] = last
            self._down(1)
        return top

    # Percolate up
    def _up(self, i):
        while i > 1:
            p = i // 2
            if self._higher(self.array[i], self.array[p]):
                self.array[i], self.array[p] = self.array[p], self.array[i]
                i = p
            else:
                break

    # Percolate down
    def _down(self, i):
        n = self.get_size()
        while True:
            num = 2 * i
            r = num + 1
            best = i
            if num <= n and self._higher(self.array[num], self.array[best]):
                best = num
            if r <= n and self._higher(self.array[r], self.array[best]):
                best = r
            if best == i:
                break
            self.array[i], self.array[best] = self.array[best], self.array[i]
            i = best

    # Comparison (smaller means higher priority)
    def _higher(self, a, b):
        return a < b

    # Iterate over the elements
    def __iter__(self):
        for i in range(1, len(self.array)):
            yield self.array[i]
