"""Greedy route construction and 2-opt local improvement."""

from math import inf
from typing import Mapping, Sequence

DistanceMatrix = Mapping[str, Mapping[str, float]]


def route_length(route: Sequence[str], distances: DistanceMatrix, return_to_start: bool = True) -> float:
    """Calculate route length; optionally include the final return leg."""
    if len(route) <= 1:
        return 0.0
    total = 0.0
    for first, second in zip(route, route[1:]):
        total += distances[first][second]
    if return_to_start:
        total += distances[route[-1]][route[0]]
    return total


def nearest_neighbour_route(stops: Sequence[str], distances: DistanceMatrix,
                            start: str) -> list[str]:
    """Build a tour by repeatedly visiting the nearest unvisited stop.

    Time: O(n^2). This is a heuristic, not an exact TSP solver.
    """
    unique_stops = list(dict.fromkeys(stops))
    if start not in unique_stops:
        unique_stops.insert(0, start)
    unvisited = set(unique_stops)
    unvisited.remove(start)
    route = [start]

    while unvisited:
        current = route[-1]
        next_stop = min(unvisited, key=lambda stop: distances[current].get(stop, inf))
        if distances[current].get(next_stop, inf) == inf:
            raise ValueError(f"no route from {current!r} to remaining stops")
        route.append(next_stop)
        unvisited.remove(next_stop)

    return route


def two_opt(route: Sequence[str], distances: DistanceMatrix) -> list[str]:
    """Improve a closed tour by reversing segments while distance decreases.

    Repeats until a full pass finds no improvement. Time: O(n^2) per pass.
    """
    best = list(route)
    if len(best) < 4:
        return best

    improved = True
    while improved:
        improved = False
        best_distance = route_length(best, distances, return_to_start=True)
        for i in range(1, len(best) - 1):
            for k in range(i + 1, len(best)):
                candidate = best[:i] + list(reversed(best[i:k + 1])) + best[k + 1:]
                candidate_distance = route_length(candidate, distances, return_to_start=True)
                if candidate_distance + 1e-9 < best_distance:
                    best = candidate
                    improved = True
                    break
            if improved:
                break
    return best
