from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        p = list(range(n))

        def find(x):
            while p[x] != x:
                p[x] = p[p[x]]
                x = p[x]
            return x

        for a, b in pairs:
            ra = find(a)
            rb = find(b)
            if ra != rb:
                p[rb] = ra

        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)

        res = list(s)
        for idxs in groups.values():
            chars = sorted(res[i] for i in idxs)
            for i, c in zip(idxs, chars):
                res[i] = c

        return "".join(res)
