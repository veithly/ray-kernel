# ray-kernel

Find losing positions in a sparse, symmetric subtraction game without
materializing the square grid or computing all Grundy numbers.
Python 3.9+, standard library, MIT.

Supply distinct nonnegative coordinates as unordered edges. An edge
represents both orientations of its endpoints. A move decreases one
coordinate or decreases both by the same positive amount, and must
land on a present cell. Intermediate holes do not obstruct movement.
An optional blocked index removes every edge touching it. Normal play:
a player with no legal move loses.

```python
from ray_kernel import upper_zeros

edges = [(0, 1), (1, 2), (3, 4), (3, 5)]
assert upper_zeros(edges) == ((0, 1), (3, 5))
assert upper_zeros(edges, blocked=[1]) == ((3, 4),)
```

**Why sorted pairs work.** Swapping coordinates preserves moves and
therefore preserves losing positions. Process upper pairs in lexicographic
order. From an upper pair (x,y), every reachable upper pair comes earlier;
every reachable lower pair is the transpose of an earlier upper pair.
An earlier losing pair blocks (x,y) exactly when they share an endpoint
or the positive difference y−x: use the transpose if the earlier second
coordinate equals x. Thus the two sets of used endpoints and differences
identify every move to a losing position. If neither test succeeds, mark
the new pair as losing. Expected O(E log E) time and O(E) space for E
distinct edges, plus input traversal, assuming unit-cost hashing and
comparisons. The coordinate range does not determine storage.

**Test:** run `python -B -m doctest ray_kernel.py` and
`python -B -m unittest -v`. Tests compare against an independent
full-board mex implementation on all 1,024 graphs on five vertices,
both unblocked and with each possible single vertex removed.
