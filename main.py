from trie import Trie

places = ["Home", "Hospital", "Mall", "School", "Park"]

trie = Trie()
for place in places:
    trie.insert(place)

print("Search 'Ho':", trie.search_prefix("Ho"))
print("Search 'S':", trie.search_prefix("S"))
print("Search 'Pa':", trie.search_prefix("Pa"))
