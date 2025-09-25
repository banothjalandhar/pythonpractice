class BloomFilter:
    def __init__(self, size, hash_functions):
        self.size = size
        self.hash_functions = hash_functions
        self.bit_array = [False] * size

    def add(self, item):
        for i in range(self.hash_functions):
            index = self.hash(item, i)
            self.bit_array[index] = True

    def contains(self, item):
        for i in range(self.hash_functions):
            index = self.hash(item, i)
            if not self.bit_array[index]:
                return False
        return True

    def hash(self, item, seed):
        hash_val = 0
        for char in str(item):
            hash_val = (hash_val * seed) + ord(char)
        return hash_val % self.size


# Example usage:
blf = BloomFilter(20, 3)  # Bloom filter with size 20 and 3 hash functions
blf.add("apple")
blf.add("banana")
blf.add("cherry")

print(blf.contains("apple"))   # True
print(blf.contains("banana"))  # True
print(blf.contains("grape"))   # False
