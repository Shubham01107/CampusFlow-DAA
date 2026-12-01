"""Stable Merge Sort implementation."""

from typing import Callable, Iterable, TypeVar

T = TypeVar("T")
K = TypeVar("K")


def merge_sort(items: Iterable[T], key: Callable[[T], K] = lambda x: x,
               reverse: bool = False) -> list[T]:
    """Return a new stable sorted list using Merge Sort.

    Time: O(n log n). Auxiliary space: O(n).
    """
    values = list(items)
    if len(values) <= 1:
        return values

    middle = len(values) // 2
    left = merge_sort(values[:middle], key=key, reverse=reverse)
    right = merge_sort(values[middle:], key=key, reverse=reverse)

    merged: list[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        left_key, right_key = key(left[i]), key(right[j])
        # Choosing left on equality preserves stability.
        take_left = left_key >= right_key if reverse else left_key <= right_key
        if take_left:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged
