"""Find distances from one node, even when some weights are negative."""

from math import inf


def bellman_ford(size: int, edges: list[tuple[int, int, int]], start: int) -> list[float]:
    distance = [inf] * size
    distance[start] = 0

    # A path without repeated nodes has at most size - 1 edges.
    for _ in range(size - 1):
        for source, target, weight in edges:
            new_distance = distance[source] + weight
            if new_distance < distance[target]:
                distance[target] = new_distance

    # A further improvement means we can keep reducing the cost.
    for source, target, weight in edges:
        if distance[source] + weight < distance[target]:
            raise ValueError("A negative cycle is reachable from the start.")

    return distance


if __name__ == "__main__":
    # Each edge is (source, target, weight).
    edges = [(0, 1, 4), (0, 2, 1), (1, 3, 1), (2, 1, -2)]
    print(bellman_ford(4, edges, 0))  # [0, -1, 1, 0]
