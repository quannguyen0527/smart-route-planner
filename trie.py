class TrieNode:
    def __init__(self):
        self.children = {}  # maps character → TrieNode
        self.is_end = False # True if a word ends here

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word.lower():  # lowercase for uniform search
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search_prefix(self, prefix):
        node = self.root
        for ch in prefix.lower():
            if ch not in node.children:
                return []  # prefix not found
            node = node.children[ch]
        return self._collect(node, prefix.lower())

    def _collect(self, node, prefix):
        results = []
        if node.is_end:
            results.append(prefix)
        for ch, child in node.children.items():
            results += self._collect(child, prefix + ch)
        return results
