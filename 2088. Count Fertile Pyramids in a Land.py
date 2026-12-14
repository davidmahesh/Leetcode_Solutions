class Solution:
    def countPyramids(self, grid):
        def count(g):
            m, n = len(g), len(g[0])
            dp = g[-1][:]
            res = 0
            for r in range(m - 2, -1, -1):
                ndp = g[r][:]
                for c in range(1, n - 1):
                    if ndp[c]:
                        m1 = dp[c - 1] if dp[c - 1] < dp[c] else dp[c]
                        v = 1 + (m1 if m1 < dp[c + 1] else dp[c + 1])
                        ndp[c] = v
                        res += v - 1
                dp = ndp
            return res

        return count(grid) + count(grid[::-1])
