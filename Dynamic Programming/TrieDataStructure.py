class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word

    def starts_with(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True

# Example Usage:
trie = Trie()

# Insert words
words = ["apple", "banana", "app", "apricot","orange"]
for word in words:
    trie.insert(word)

# Search for a key
print("Search 'apple':", trie.search("apple"))  # Output: Search 'apple': True
print("Search 'orange':", trie.search("orange"))  # Output: Search 'orange': False

# Check if a string starts with a prefix
print("Starts with 'app':", trie.starts_with("app"))  # Output: Starts with 'app': True
print("Starts with 'ora':", trie.starts_with("ora"))  # Output: Starts with 'ora': False
