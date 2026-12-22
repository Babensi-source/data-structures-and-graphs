import math


# A hash map where each key is a string


class HashMap:

    def __init__(self, init_capacity=8, load_factor=0.75):
        self.delete = object()  # Delete object
        self.size = 0
        self.load_factor = load_factor
        self.capacity = self.next_prime(init_capacity)
        self.table = [None] * self.capacity

    # Return next larger prime number
    def next_prime(self, n):
        if n <= 2:
            return 2
        p = n
        if p % 2 == 0:
            p += 1
        while not self._is_prime(p):
            p += 2
        return p

    def _is_prime(self, n):
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        limit = int(math.sqrt(n))
        i = 3
        while i <= limit:
            if n % i == 0:
                return False
            i += 2
        return True

    # Display table content. Only non-empty slots
    def __str__(self):
        txt = "Table content, only non-empty slots\n"
        for i in range(self.capacity):
            if self.table[i] is not None:
                txt += f"{i}\t{self.table[i]}\n"
        return txt

    # Element count
    def get_size(self):
        return self.size

    # Table size
    def get_capacity(self):
        return self.capacity

    # Load factor
    def get_loadfactor(self):
        return self.load_factor

    # Prime number based hash function for strings
    def prime_hash(self, str):
        h = 0
        p = 37
        for ch in str:
            h = (h * p + ord(ch))
        return h

    # Increase table size. The size is always a prime number
    def rehash(self):
        # Keep the old table
        old_table = self.table

        # New capacity: next prime after doubling
        self.capacity = self.next_prime(self.capacity * 2)
        self.table = [None] * self.capacity

        # Reset size, put() counts every element again
        self.size = 0

        # Move all old entries into the new, larger table
        for entry in old_table:
            if entry is not None and entry is not self.delete:
                key, value = entry
                self.put(key, value)

    def _find_slot(self, key):
        start = self.prime_hash(key) % self.capacity
        first_deleted = None

        i = 0
        while i < self.capacity:
            idx = (start + i * i) % self.capacity
            entry = self.table[idx]

            if entry is None:
                if first_deleted is not None:
                    return first_deleted, False
                return idx, False

            if entry is self.delete:
                if first_deleted is None:
                    first_deleted = idx
            else:
                k, v = entry
                if k == key:
                    return idx, True
            i += 1

        if first_deleted is not None:
            return first_deleted, False
        return -1, False

    # Add key/value pair if key not already added.
    # Updates value if key already added.
    def put(self, key, value):
        # Rehash first if the table is getting full
        if (self.size + 1) / self.capacity > self.load_factor:
            self.rehash()

        idx, found = self._find_slot(key)

        # No free slot found (should not happen after the rehash above)
        if idx == -1:
            self.rehash()
            idx, found = self._find_slot(key)

        # Store the pair in its slot
        self.table[idx] = (key, value)

        # A new key increases the size
        if not found:
            self.size += 1

    # Returns value for a given key, returns None for missing key.
    def get(self, key):
        idx, found = self._find_slot(key)
        if found:
            return self.table[idx][1]
        return None

    # Remove key/value pair for given key.
    # Returns True if successful, returns False if key is missing.
    def remove(self, key):
        idx, found = self._find_slot(key)
        if not found:
            return False
        self.table[idx] = self.delete
        self.size -= 1
        return True

    # Returns all key/value pairs as a list of tuples.
    # Does not include None and Delete entries
    def as_list(self):
        lst = []
        for entry in self.table:
            if entry is None or entry is self.delete:
                continue
            lst.append(entry)
        return lst
