from math import inf


def dijkstra(graph: list[list[tuple[int, int]]], start: int) -> list[float]:
    distance = [inf] * len(graph)
    distance[start] = 0
    visited = set()

    while True:
        closest = None
        best = inf
        for node in range(len(graph)):
            if node not in visited and distance[node] < best:
                closest = node
                best = distance[node]

        if closest is None:
            break

        visited.add(closest)
        for neighbor, weight in graph[closest]:
            new_distance = best + weight
            if new_distance < distance[neighbor]:
                distance[neighbor] = new_distance

    return distance


if __name__ == "__main__":
    graph = [
        [(1, 4), (2, 1)],
        [(3, 1)],
        [(1, 2)],
        [],
    ]
    print(dijkstra(graph, 0))
