# python3 jar.py

class Jar:

    def __init__(self, capacity=12):
        
        if type(capacity) != int or capacity < 0 :
            raise ValueError("non-negative")
        self._capacity = capacity
        self._size = 0


    def __str__(self):
        return self._size *"🍪"

    def deposit(self, n):
        if type(n) != int or n <= 0:
                raise ValueError
        
        if self._size + n > self._capacity:
            raise ValueError
        
        self._size+= n

    def withdraw(self, n):
        if type(n) != int or n <= 0:
            raise ValueError
        
        if n > self._size:
            raise ValueError

        self._size-= n
    
    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size


# def main():

#     jar = Jar(capacity=15)
#     jar.deposit(3)
#     print(jar)

# if __name__ == "__main__":
#     main()