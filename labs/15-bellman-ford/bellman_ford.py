from math import inf


def bellman_ford(size: int, edges: list[tuple[int, int, int]], start: int) -> list[float]:
    distance = [inf] * size
    distance[start] = 0

    for _ in range(size - 1):
        for source, target, weight in edges:
            new_distance = distance[source] + weight
            if new_distance < distance[target]:
                distance[target] = new_distance

    for source, target, weight in edges:
        if distance[source] + weight < distance[target]:
            raise ValueError("A negative cycle is reachable from the start.")

    return distance


if __name__ == "__main__":
    edges = [(0, 1, 4), (0, 2, 1), (1, 3, 1), (2, 1, -2)]
    print(bellman_ford(4, edges, 0))
