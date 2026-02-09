import heapq

def dijkstra(graph, start, end):
    heap = [(0, start, [])]
    visited = set()

    while heap:
        cost, node, path = heapq.heappop(heap)

        if node in visited:
            continue
        visited.add(node)

        path = path + [node]

        if node == end:
            return cost, path
        
        for neighbor, distance, traffic in graph.neighbors(node):
            if neighbor not in visited:
                heapq.heappush(heap, (cost + distance + traffic, neighbor, path))

    return float('inf'), []    
        