class Solution:
    def friendRequests(self, n, restrictions, requests):
        p = list(range(n))
        comp = [1 << i for i in range(n)]
        bad = [0] * n
        for x, y in restrictions:
            bad[x] |= 1 << y
            bad[y] |= 1 << x

        def find(x):
            while p[x] != x:
                p[x] = p[p[x]]
                x = p[x]
            return x

        ans = []
        for u, v in requests:
            ru = find(u)
            rv = find(v)
            if ru == rv:
                ans.append(True)
            elif comp[ru] & bad[rv]:
                ans.append(False)
            else:
                p[rv] = ru
                comp[ru] |= comp[rv]
                bad[ru] |= bad[rv]
                ans.append(True)
        return ans
