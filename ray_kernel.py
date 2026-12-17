"""Losing pairs on a finite symmetric game board, using only sparse edges."""
from typing import Iterable, Tuple

Pair = Tuple[int, int]


def upper_zeros(edges: Iterable[Pair], *, blocked: Iterable[int] = ()) -> Tuple[Pair, ...]:
    """Return exactly one orientation (x < y) of each losing position.

    A move decreases one coordinate, or both by the same positive integer.
    Only the landing square has to exist. Input pairs implicitly include the
    reverse pair. Self-pairs and non-natural coordinates are invalid.

    >>> upper_zeros([(0, 1), (1, 2), (3, 4), (3, 5)])
    ((0, 1), (3, 5))
    >>> upper_zeros([(0, 1), (1, 2), (3, 4), (3, 5)], blocked=[1])
    ((3, 4),)
    """
    occupied = set()
    for x in blocked:
        if type(x) is not int or x < 0:
            raise ValueError("blocked indices must be natural numbers")
        occupied.add(x)
    cells = set()
    for x, y in edges:
        if type(x) is not int or type(y) is not int or min(x, y) < 0 or x == y:
            raise ValueError("edges must join distinct natural numbers")
        cells.add((x, y) if x < y else (y, x))
    distances = set()
    result = []
    for x, y in sorted(cells):
        if x in occupied or y in occupied or y - x in distances:
            continue
        occupied.update((x, y))
        distances.add(y - x)
        result.append((x, y))
    return tuple(result)
