"""High-level CampusFlow operations."""

from campusflow.algorithms.merge_sort import merge_sort
from campusflow.algorithms.knapsack import KnapsackItem, solve_knapsack
from campusflow.algorithms.dijkstra import dijkstra, reconstruct_path
from campusflow.algorithms.route_optimization import nearest_neighbour_route, two_opt, route_length
from campusflow.data_loader import load_json, build_graph, all_pairs_shortest_distances


def run_optimization() -> dict:
    locations = load_json("campus_locations.json")
    work_orders = load_json("work_orders.json")
    supplies = load_json("supply_items.json")

    sorted_orders = merge_sort(
        work_orders["work_orders"],
        key=lambda item: (item["priority"], -item["estimated_minutes"]),
        reverse=True,
    )

    knapsack_items = [
        KnapsackItem(item["name"], int(item["weight"]), int(item["value"]))
        for item in supplies["items"]
    ]
    knapsack_result = solve_knapsack(knapsack_items, int(supplies["capacity"]))

    graph = build_graph(locations)
    source = locations["operations_office"]
    distances, predecessors = dijkstra(graph, source)

    stop_ids = locations["delivery_stops"]
    all_distances = all_pairs_shortest_distances(graph)
    distance_matrix = {
        first: {second: all_distances[first][second] for second in stop_ids}
        for first in stop_ids
    }
    initial_route = nearest_neighbour_route(stop_ids, distance_matrix, start=source)
    improved_route = two_opt(initial_route, distance_matrix)

    return {
        "locations": locations,
        "sorted_orders": sorted_orders,
        "knapsack": knapsack_result,
        "source": source,
        "distances": distances,
        "predecessors": predecessors,
        "initial_route": initial_route,
        "improved_route": improved_route,
        "initial_route_length": route_length(initial_route, distance_matrix),
        "improved_route_length": route_length(improved_route, distance_matrix),
    }
