import itertools
import unittest

from ray_kernel import upper_zeros


def full_game(edges, blocked=()):
    cells = {(i, j) for x, y in edges if x not in blocked and y not in blocked
             for i, j in ((x, y), (y, x))}
    values = {}
    for x, y in sorted(cells, key=lambda z: sum(z)):
        forbidden = {g for (i, j), g in values.items()
                     if (i == x and j < y) or (j == y and i < x) or x-i == y-j > 0}
        mex = 0
        while mex in forbidden:
            mex += 1
        values[x, y] = mex
    return tuple(sorted(z for z, v in values.items() if not v and z[0] < z[1]))


class TestKernel(unittest.TestCase):
    def test_all_five_vertex_graphs(self):
        pairs = list(itertools.combinations(range(5), 2))
        for mask in range(1 << len(pairs)):
            graph = [p for i, p in enumerate(pairs) if mask >> i & 1]
            for blocked in [()] + [(i,) for i in range(5)]:
                self.assertEqual(upper_zeros(graph, blocked=blocked), full_game(graph, blocked))

    def test_sparse_and_duplicates(self):
        n = 10**30
        graph = [(n, 7), (7, n), (18, n+11), (18, n+19)]
        self.assertEqual(upper_zeros(iter(graph)), ((7, n), (18, n+19)))
        self.assertEqual(upper_zeros(graph, blocked=[18, 7]), ())

    def test_invalid(self):
        for edge in [(1, 1), (-1, 2), (False, 3), (0, 3.0), ("2", 0)]:
            with self.assertRaises(ValueError):
                upper_zeros([edge])
        with self.assertRaises(ValueError):
            upper_zeros([], blocked=[-1])


if __name__ == "__main__":
    unittest.main()
