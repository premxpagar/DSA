
class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        ans = []

        for u, v in requests:
            pu, pv = find(u), find(v)

            if pu == pv:
                ans.append(True)
                continue

            valid = True

            for x, y in restrictions:
                px, py = find(x), find(y)

                if (px == pu and py == pv) or (px == pv and py == pu):
                    valid = False
                    break

            ans.append(valid)

            if valid:
                parent[pu] = pv

        return ans
