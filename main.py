from graph import Graph

g = Graph()
g.add_road("Home", "Mall", 5, 2)

print(g.neighbors("Home"))
print(g.neighbors("Mall"))