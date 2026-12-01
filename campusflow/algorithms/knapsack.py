"""0/1 Knapsack using bottom-up dynamic programming."""

from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class KnapsackItem:
    name: str
    weight: int
    value: int


@dataclass
class KnapsackResult:
    selected_items: list[KnapsackItem]
    total_weight: int
    total_value: int
    capacity: int


def solve_knapsack(items: Sequence[KnapsackItem], capacity: int) -> KnapsackResult:
    """Select each item at most once while maximizing value under capacity.

    Time: O(n * capacity). Space: O(n * capacity).
    Weights and capacity are integer units.
    """
    if capacity < 0:
        raise ValueError("capacity must be non-negative")
    for item in items:
        if item.weight < 0:
            raise ValueError(f"item weight cannot be negative: {item.name}")

    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i, item in enumerate(items, start=1):
        for cap in range(capacity + 1):
            dp[i][cap] = dp[i - 1][cap]
            if item.weight <= cap:
                candidate = item.value + dp[i - 1][cap - item.weight]
                if candidate > dp[i][cap]:
                    dp[i][cap] = candidate

    selected: list[KnapsackItem] = []
    cap = capacity
    for i in range(n, 0, -1):
        if dp[i][cap] != dp[i - 1][cap]:
            item = items[i - 1]
            selected.append(item)
            cap -= item.weight

    selected.reverse()
    return KnapsackResult(
        selected_items=selected,
        total_weight=sum(item.weight for item in selected),
        total_value=sum(item.value for item in selected),
        capacity=capacity,
    )
