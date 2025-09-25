# Define a class representing a node in a hash table
class HashNode:
    # Constructor to initialize the node with key, value, and next pointer
    def __init__(self, key, value):
        self.key = key
        self.value = value

# Define a class representing a hash table
class HashTable:
    # Constructor to initialize the hash table with a given size
    def __init__(self, size):
        self.size = size
        # Initialize the table as a list of 'size' elements, each initialized to None
        self.table = [None] * size

    # Method to insert a key-value pair into the hash table
    def insert(self, key, value):
        # Compute the initial index using the hash function
        index = self._hash_function(key)
        # Linear probing to find the next available slot
        while self.table[index] is not None and self.table[index].key != key:
            index = (index + 1) % self.size
        # Store the key-value pair at the computed index
        self.table[index] = HashNode(key, value)

    # Method to search for a key in the hash table and return its corresponding value
    def search(self, key):
        # Compute the initial index using the hash function
        index = self._hash_function(key)
        # Linear probing to search for the key
        while self.table[index] is not None:
            if self.table[index].key == key:
                return self.table[index].value
            index = (index + 1) % self.size
        # Key not found
        return None

    # Helper method to compute the hash value of a key
    def _hash_function(self, key):
        return key % self.size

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

