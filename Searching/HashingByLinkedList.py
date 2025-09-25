# Define a class representing a node in a linked list
class Node:
    # Constructor to initialize the node with key, value, and next pointer
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None

# Define a hash function that computes the hash value of a key based on table size
def hash_key(key, l):
    return key % l

# Define a class representing a hash table
class HashTable:
    # Constructor to initialize the hash table with a given size
    def __init__(self, size):
        self.size = size
        # Initialize the table as a list of 'size' elements, each initialized to None
        self.table = [None] * size

    # Method to insert a key-value pair into the hash table
    def insert(self, key, value):
        # Compute the index using the hash function
        index = hash_key(key, self.size)
        # If the slot at the index is empty, create a new node and store it there
        if self.table[index] is None:
            self.table[index] = Node(key, value)
        else:
            # If the slot is not empty, handle collision using chaining
            current = self.table[index]
            # Traverse the linked list until the end
            while current.next is not None:
                current = current.next
            # Insert a new node at the end of the linked list
            current.next = Node(key, value)

    # Method to search for a key in the hash table and return its corresponding value
    def search(self, key):
        # Compute the index using the hash function
        index = hash_key(key, self.size)
        # Start from the head of the linked list at the computed index
        current = self.table[index]
        # Traverse the linked list
        while current is not None:
            # If the current node's key matches the target key, return its value
            if current.key == key:
                return current.value
            # Move to the next node in the linked list
            current = current.next
        # If the key is not found, return None
        return None

# Test the HashTable class
hash_table = HashTable(10)
hash_table.insert(3, 'apple')
hash_table.insert(2, 'banana')
hash_table.insert(9, 'orange')
hash_table.insert(11, 'grape')
hash_table.insert(7, 'watermelon')


# Print key-value pairs for testing
print(f'Key: 3, Value: {hash_table.search(3)}')
print(f'Key: 2, Value: {hash_table.search(2)}')
print(f'Key: 9, Value: {hash_table.search(9)}')
print(f'Key: 11, Value: {hash_table.search(11)}')
print(f'Key: 7, Value: {hash_table.search(7)}')


