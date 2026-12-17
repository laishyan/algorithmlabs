"""Find shortest distances between all pairs of nodes."""

from math import inf


def floyd_warshall(graph: list[list[float]]) -> list[list[float]]:
    size = len(graph)
    distance = [row.copy() for row in graph]

    # Try each node as an extra stop on the way from start to end.
    for middle in range(size):
        for start in range(size):
            for end in range(size):
                via_middle = distance[start][middle] + distance[middle][end]
                if via_middle < distance[start][end]:
                    distance[start][end] = via_middle

    for node in range(size):
        if distance[node][node] < 0:
            raise ValueError("The graph contains a negative cycle.")
    return distance


if __name__ == "__main__":
    # Zero on the diagonal, inf where there is no direct edge.
    graph = [
        [0, 4, 1, inf],
        [inf, 0, inf, 1],
        [inf, 2, 0, inf],
        [inf, inf, inf, 0],
    ]
    for row in floyd_warshall(graph):
        print(row)  # First row matches Dijkstra: [0, 3, 1, 4]
