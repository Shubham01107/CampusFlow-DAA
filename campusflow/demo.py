"""Run the CampusFlow end-to-end demonstration."""

from campusflow.optimizer import run_optimization
from campusflow.algorithms.dijkstra import reconstruct_path


def main() -> None:
    result = run_optimization()

    print("\n" + "=" * 68)
    print(" CAMPUSFLOW — CAMPUS LOGISTICS & RESOURCE OPTIMIZATION")
    print("=" * 68)

    print("\n1) WORK ORDERS — MERGE SORT (priority: high to low)")
    for order in result["sorted_orders"]:
        print(f"  {order['id']:>4} | {order['priority']:<8} | "
              f"{order['title']:<34} | {order['estimated_minutes']} min")

    knapsack = result["knapsack"]
    print("\n2) SUPPLY SELECTION — 0/1 KNAPSACK (DYNAMIC PROGRAMMING)")
    for item in knapsack.selected_items:
        print(f"  - {item.name}: weight={item.weight}, value={item.value}")
    print(f"  Total weight: {knapsack.total_weight}/{knapsack.capacity}")
    print(f"  Total utility value: {knapsack.total_value}")

    print(f"\n3) SHORTEST PATHS — DIJKSTRA (source: {result['source']})")
    for node, distance in result["distances"].items():
        path = reconstruct_path(result["predecessors"], node)
        print(f"  {node:<18} distance={distance:>5.1f} | path: {' -> '.join(path)}")

    print("\n4) DELIVERY TOUR — NEAREST NEIGHBOUR + 2-OPT")
    print("  Initial route :", " -> ".join(result["initial_route"] + [result["initial_route"][0]]))
    print(f"  Initial length: {result['initial_route_length']:.1f} distance units")
    print("  Improved route:", " -> ".join(result["improved_route"] + [result["improved_route"][0]]))
    print(f"  Improved length: {result['improved_route_length']:.1f} distance units")

    print("\nNote: route planning is heuristic; shortest-path distances are based on")
    print("the sample campus graph. Replace the JSON datasets for your own scenario.")
    print("=" * 68)


if __name__ == "__main__":
    main()
