from collections import defaultdict

class Graph:
    def __init__(self):
        self.adj = defaultdict(list)

    def add_road(self, src, dest, distance, traffic):
        self.adj[src].append((dest, distance, traffic))
        self.adj[dest].append((src, distance, traffic)) 
        
    def neighbors(self, node):
        return self.adj[node]