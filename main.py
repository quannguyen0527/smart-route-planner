from graph import Graph
from route_finder import dijkstra

g = Graph()
g.add_road("Home", "Mall", 5, 2)
g.add_road("Mall", "Hospital", 4, 1)
g.add_road("Home", "School", 7, 3)
g.add_road("School", "Hospital", 2, 2)

cost, path = dijkstra(g, "Home", "Hospital")
print("Fastest path:", path)
print("Total cost:", cost)