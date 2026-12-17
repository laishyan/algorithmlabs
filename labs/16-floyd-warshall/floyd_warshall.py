from math import inf


def floyd_warshall(graph: list[list[float]]) -> list[list[float]]:
    size = len(graph)
    distance = [row.copy() for row in graph]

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
    graph = [
        [0, 4, 1, inf],
        [inf, 0, inf, 1],
        [inf, 2, 0, inf],
        [inf, inf, inf, 0],
    ]
    for row in floyd_warshall(graph):
        print(row)
