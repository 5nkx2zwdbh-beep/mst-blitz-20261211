#!/usr/bin/env python3
"""Minimum spanning tree total weight, Kruskal + union-find.

Reads n m then m edges (u v w) from stdin, prints the exact MST
total or -1 when disconnected. Standard library only, revised after sample check.
"""
import sys


def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n, m = data[0], data[1]
    edges = []
    i = 2
    for _ in range(m):
        if i + 2 >= len(data):
            break
        u, v, w = data[i], data[i + 1], data[i + 2]
        i += 3
        if u != v:
            edges.append((w, u, v))
    edges.sort()
    parent = list(range(n))  # union-find roots, path halving below
    rank = [0] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    taken = 0
    for w, u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            if rank[ru] < rank[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            if rank[ru] == rank[rv]:
                rank[ru] += 1
            total += w
            taken += 1
            if taken == n - 1:
                break
    print(total if taken == n - 1 else -1)


if __name__ == "__main__":
    solve()
