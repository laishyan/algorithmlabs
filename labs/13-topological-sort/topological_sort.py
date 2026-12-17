"""Order tasks so that each prerequisite comes first."""

from collections import deque


def topological_sort(graph: dict[str, list[str]]) -> list[str]:
    remaining = {}
    for task in graph:
        remaining[task] = 0

    # Count how many prerequisites each task has.
    for task in graph:
        for next_task in graph[task]:
            remaining[next_task] += 1

    ready = deque()
    for task in graph:
        if remaining[task] == 0:
            ready.append(task)

    order = []
    while ready:
        task = ready.popleft()
        order.append(task)
        for next_task in graph[task]:
            remaining[next_task] -= 1
            if remaining[next_task] == 0:
                ready.append(next_task)

    if len(order) != len(graph):
        raise ValueError("The tasks contain a cycle.")
    return order


if __name__ == "__main__":
    tasks = {
        "Mix": ["Bake"],
        "Bake": ["Cool"],
        "Cool": ["Decorate"],
        "Decorate": [],
    }
    print(topological_sort(tasks))  # Mix, Bake, Cool, Decorate
