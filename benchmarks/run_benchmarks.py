"""Reproducible, illustrative timing benchmarks for CampusFlow algorithms."""

import csv
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from campusflow.algorithms.merge_sort import merge_sort
from campusflow.algorithms.knapsack import KnapsackItem, solve_knapsack
from campusflow.algorithms.dijkstra import dijkstra


def timed(callable_obj, repeats=3):
    samples = []
    for _ in range(repeats):
        start = time.perf_counter()
        callable_obj()
        samples.append(time.perf_counter() - start)
    return sum(samples) / len(samples)


def main():
    random.seed(42)
    rows = []

    for size in (100, 500, 1000, 2000):
        values = [random.randint(0, 100000) for _ in range(size)]
        elapsed = timed(lambda: merge_sort(values))
        rows.append({"algorithm": "Merge Sort", "input_size": size, "average_seconds": elapsed})

    for count, capacity in ((10, 100), (25, 250), (50, 500), (75, 750)):
        items = [KnapsackItem(f"item-{i}", random.randint(1, 25), random.randint(1, 100))
                 for i in range(count)]
        elapsed = timed(lambda: solve_knapsack(items, capacity), repeats=2)
        rows.append({"algorithm": "0/1 Knapsack DP", "input_size": f"{count} items / cap {capacity}",
                     "average_seconds": elapsed})

    for size in (25, 50, 100, 200):
        graph = {i: {} for i in range(size)}
        for i in range(size):
            for j in range(i + 1, min(size, i + 5)):
                weight = random.randint(1, 20)
                graph[i][j] = weight
                graph[j][i] = weight
        elapsed = timed(lambda: dijkstra(graph, 0))
        rows.append({"algorithm": "Dijkstra", "input_size": size, "average_seconds": elapsed})

    output = ROOT / "benchmarks" / "results.csv"
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["algorithm", "input_size", "average_seconds"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Benchmark results saved to: {output}")

    try:
        import matplotlib.pyplot as plt
        labels = [f"{r['algorithm']} ({r['input_size']})" for r in rows]
        times = [r["average_seconds"] for r in rows]
        plt.figure(figsize=(11, 5))
        plt.bar(range(len(rows)), times)
        plt.xticks(range(len(rows)), labels, rotation=45, ha="right")
        plt.ylabel("Average execution time (seconds)")
        plt.title("CampusFlow — Illustrative Algorithm Benchmarks")
        plt.tight_layout()
        chart = ROOT / "benchmarks" / "benchmark_chart.png"
        plt.savefig(chart, dpi=160)
        print(f"Benchmark chart saved to: {chart}")
        plt.close()
    except ImportError:
        print("Matplotlib not installed; CSV created, chart skipped.")


if __name__ == "__main__":
    main()
