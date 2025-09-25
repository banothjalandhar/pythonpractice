class SuffixTreeNode:
    def __init__(self):
        self.children = {}
        self.suffix_link = None
        self.start = None
        self.end = None


class SuffixTree:
    def __init__(self, text):
        self.root = SuffixTreeNode()
        self.text = text
        self.build_suffix_tree()

    def build_suffix_tree(self):
        n = len(self.text)
        for i in range(n):
            self.add_suffix(i)

    def add_suffix(self, suffix_start):
        node = self.root
        text = self.text
        n = len(text)
        for i in range(suffix_start, n):
            if text[i] not in node.children:
                node.children[text[i]] = SuffixTreeNode()
            node = node.children[text[i]]

    def search(self, pattern):
        node = self.root
        n = len(pattern)
        for i in range(n):
            if pattern[i] not in node.children:
                return False
            node = node.children[pattern[i]]
        return True


# Example usage
text = "banana"
suffix_tree = SuffixTree(text)

# Search for a pattern
pattern = "ana"
print("Pattern '{}' found in text: {}".format(pattern, suffix_tree.search(pattern)))

# Search for another pattern
pattern = "nan"
print("Pattern '{}' found in text: {}".format(pattern, suffix_tree.search(pattern)))
pattern = "can"
print("Pattern '{}' found in text: {}".format(pattern, suffix_tree.search(pattern)))