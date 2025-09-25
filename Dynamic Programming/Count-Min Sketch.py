class CountMinSketch:
    def __init__(self, width, depth):
        self.width = width
        self.depth = depth
        self.count_matrix = [[0] * width for _ in range(depth)]
        self.hash_functions = [self.generate_hash_function() for _ in range(depth)]

    def generate_hash_function(self):
        # We can use a simple modular hashing function
        a = 63689
        b = 378551
        prime = 4294967291  # Large prime number
        return lambda x: (a * hash(x) + b) % prime % self.width

    def update(self, item, count):
        for i in range(self.depth):
            hash_val = self.hash_functions[i](item)
            self.count_matrix[i][hash_val] += count

    def estimate(self, item):
        min_count = float('inf')
        for i in range(self.depth):
            hash_val = self.hash_functions[i](item)
            count = self.count_matrix[i][hash_val]
            min_count = min(min_count, count)
        return min_count


# Example usage:
cms = CountMinSketch(100, 5)  # Count-Min Sketch with width 100 and depth 5
cms.update("apple", 3)
cms.update("banana", 5)
cms.update("cherry", 2)

print(cms.estimate("apple"))   # Output: 3
print(cms.estimate("banana"))  # Output: 5
print(cms.estimate("grape"))   # Output: 0 (Not present in the sketch, returns minimum count)
