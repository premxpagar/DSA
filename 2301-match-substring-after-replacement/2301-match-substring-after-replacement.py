class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp = [[False] * 128 for _ in range(128)]

        for old, new in mappings:
            mp[ord(old)][ord(new)] = True

        m = len(sub)

        for i in range(len(s) - m + 1):
            for j in range(m):
                a = sub[j]
                b = s[i + j]

                if a != b and not mp[ord(a)][ord(b)]:
                    break
            else:
                return True

        return False