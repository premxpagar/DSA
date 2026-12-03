from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        group = group[:]

        # Assign a unique group to every ungrouped item
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Build groups and dependency graphs
        group_items = [[] for _ in range(m)]
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]

        item_indegree = [0] * n
        group_indegree = [0] * m

        for i in range(n):
            group_items[group[i]].append(i)

            for j in beforeItems[i]:
                if group[i] == group[j]:
                    item_graph[j].append(i)
                    item_indegree[i] += 1
                else:
                    group_graph[group[j]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo_sort(graph, indegree, nodes):
            q = deque(i for i in nodes if indegree[i] == 0)
            order = []

            while q:
                u = q.popleft()
                order.append(u)

                for v in graph[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)

            return order if len(order) == len(nodes) else []

        # Sort groups
        group_order = topo_sort(
            group_graph, group_indegree, list(range(m))
        )

        if len(group_order) != m:
            return []

        # Sort items within each group
        result = []

        for g in group_order:
            items = group_items[g]
            item_order = topo_sort(item_graph, item_indegree, items)

            if len(item_order) != len(items):
                return []

            result.extend(item_order)

        return result