"""Load the project's JSON datasets."""

import json
from pathlib import Path
from typing import Any


def load_json(filename: str) -> Any:
    data_path = Path(__file__).resolve().parent.parent / "datasets" / filename
    with data_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def build_graph(location_data: dict) -> dict[str, dict[str, float]]:
    graph = {location["id"]: {} for location in location_data["locations"]}
    for edge in location_data["connections"]:
        first, second, distance = edge["from"], edge["to"], float(edge["distance"])
        graph[first][second] = distance
        graph[second][first] = distance
    return graph


def all_pairs_shortest_distances(graph: dict[str, dict[str, float]]) -> dict[str, dict[str, float]]:
    from campusflow.algorithms.dijkstra import dijkstra
    result = {}
    for source in graph:
        distances, _ = dijkstra(graph, source)
        result[source] = distances
    return result
