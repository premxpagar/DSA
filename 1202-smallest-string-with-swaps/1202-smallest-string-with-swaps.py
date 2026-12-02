class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        from collections import defaultdict

        parent = list(range(len(s)))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px, py = find(x), find(y)
            if px != py:
                parent[px] = py

        for a, b in pairs:
            union(a, b)

        groups = defaultdict(list)

        for i, ch in enumerate(s):
            groups[find(i)].append(ch)

        for group in groups.values():
            group.sort(reverse=True)

        result = []

        for i in range(len(s)):
            result.append(groups[find(i)].pop())

        return ''.join(result)