import heapq
import math

graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('A', 4), ('C', 1), ('D', 5)],
    'C': [('A', 2), ('B', 1), ('D', 8), ('E', 10)],
    'D': [('B', 5), ('C', 8), ('E', 2), ('F', 6)],
    'E': [('C', 10), ('D', 2), ('F', 3)],
    'F': [('D', 6), ('E', 3)]
}

def dijkstra(graph, source):
    # Initialize distances
    distances = {node: math.inf for node in graph}
    distances[source] = 0

    # To reconstruct paths
    previous = {node: None for node in graph}

    # Min-heap: (distance, node)
    heap = [(0, source)]

    while heap:
        current_dist, current_node = heapq.heappop(heap)

        # Skip if we already found a better path
        if current_dist > distances[current_node]:
            continue

        # Check neighbors
        for neighbor, weight in graph[current_node]:
            new_dist = current_dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                previous[neighbor] = current_node
                heapq.heappush(heap, (new_dist, neighbor))

    return distances, previous

if __name__ == "__main__":
    source_node = 'A'
    distances, previous = dijkstra(graph, source_node)

    print("Shortest distances from", source_node)
    for node, dist in distances.items():
        print(f"{source_node} → {node} = {dist}")

