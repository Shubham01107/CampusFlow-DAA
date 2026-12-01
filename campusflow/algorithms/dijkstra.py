"""Dijkstra's shortest-path algorithm using a binary min-heap."""

from heapq import heappop, heappush
from math import inf
from typing import Hashable, Mapping

Node = Hashable
Graph = Mapping[Node, Mapping[Node, float]]


def dijkstra(graph: Graph, source: Node) -> tuple[dict[Node, float], dict[Node, Node | None]]:
    """Return (distances, predecessors) from source.

    All edge weights must be non-negative.
    Time: O((V + E) log V) with a binary heap.
    """
    if source not in graph:
        raise KeyError(f"source node {source!r} is not in graph")

    for node, neighbours in graph.items():
        for neighbour, weight in neighbours.items():
            if weight < 0:
                raise ValueError(f"negative edge weight: {node!r} -> {neighbour!r}")
            if neighbour not in graph:
                raise ValueError(f"neighbour {neighbour!r} is missing from graph")

    distances = {node: inf for node in graph}
    previous: dict[Node, Node | None] = {node: None for node in graph}
    distances[source] = 0
    queue: list[tuple[float, Node]] = [(0, source)]

    while queue:
        current_distance, current = heappop(queue)
        if current_distance != distances[current]:
            continue
        for neighbour, weight in graph[current].items():
            candidate = current_distance + weight
            if candidate < distances[neighbour]:
                distances[neighbour] = candidate
                previous[neighbour] = current
                heappush(queue, (candidate, neighbour))

    return distances, previous


def reconstruct_path(previous: Mapping[Node, Node | None], target: Node) -> list[Node]:
    """Reconstruct a source-to-target path from Dijkstra predecessors."""
    if target not in previous:
        raise KeyError(f"target node {target!r} is not in predecessor map")
    path: list[Node] = []
    current: Node | None = target
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()
    return path
