class Jar:
    def __init__(self, capacity=12):
        if capacity < 0:
            raise ValueError("Capacity must be a positive number!")
        self._capacity = capacity
        self._size = 0


    def __str__(self):
        return f"🍪" * self._size

    def deposit(self, n):
        if n > self.capacity or n + self.size > self.capacity:
            raise ValueError("Too many cookies are deposited")
        self._size += n

    def withdraw(self, n):
         if n > self.size:
            raise ValueError("Too many cookies are withdrawn")
         self._size -= n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size


def main():
    jar = Jar()
    jar.deposit(15)
    print(jar)


if __name__ == "__main__":
    main()