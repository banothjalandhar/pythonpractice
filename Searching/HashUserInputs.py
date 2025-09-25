class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None

def hash_key(key, l):
    return key % l

class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size

    def insert(self, key, value):
        index = hash_key(key, self.size)
        if self.table[index] is None:
            self.table[index] = Node(key, value)
        else:
            current = self.table[index]
            while current.next is not None:
                current = current.next
            current.next = Node(key, value)

    def search(self, key):
        index = hash_key(key, self.size)
        current = self.table[index]
        while current is not None:
            if current.key == key:
                return current.value
            current = current.next
        return None

    def print_table(self):
        print("Hash Table:")
        for i in range(self.size):
            current = self.table[i]
            print(f"Index {i}: ", end="")
            while current is not None:
                print(f"({current.key}: {current.value})", end=" -> ")
                current = current.next
            print("None")

# Create a hash table with a specified size
size = int(input("Enter the size of the hash table: "))
hash_table = HashTable(size)

# Prompt the user to enter key-value pairs
while True:
    key = int(input("Enter the key (or -1 to stop): "))
    if key == -1:
        break
    value = input("Enter the value: ")
    hash_table.insert(key, value)

# Print the complete hash table
hash_table.print_table()
