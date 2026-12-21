class Solution:
    def possiblyEquals(self, s1, s2):
        n1, n2 = len(s1), len(s2)

        def bounds(s):
            n = len(s)
            lo = [0] * (n + 1)
            hi = [0] * (n + 1)
            for i in range(n - 1, -1, -1):
                if s[i].isdigit():
                    lo[i] = int(s[i]) + lo[i + 1]
                    k = i
                    val = 0
                    while k < n and s[k].isdigit():
                        val = val * 10 + int(s[k])
                        k += 1
                    hi[i] = val + hi[k]
                else:
                    lo[i] = 1 + lo[i + 1]
                    hi[i] = 1 + hi[i + 1]
            return lo, hi

        lo1, hi1 = bounds(s1)
        lo2, hi2 = bounds(s2)
        seen = set()

        def dfs(i, j, diff):
            if i == n1 and j == n2:
                return diff == 0
            if not (lo2[j] - hi1[i] <= diff <= hi2[j] - lo1[i]):
                return False

            state = (i, j, diff)
            if state in seen:
                return False
            seen.add(state)

            if diff == 0:
                if i < n1 and s1[i].isdigit():
                    val = 0
                    for k in range(i, n1):
                        if not s1[k].isdigit():
                            break
                        val = val * 10 + int(s1[k])
                        if dfs(k + 1, j, val):
                            return True
                elif j < n2 and s2[j].isdigit():
                    val = 0
                    for k in range(j, n2):
                        if not s2[k].isdigit():
                            break
                        val = val * 10 + int(s2[k])
                        if dfs(i, k + 1, -val):
                            return True
                elif i < n1 and j < n2 and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)
            elif diff < 0:
                if s1[i].isdigit():
                    val = 0
                    for k in range(i, n1):
                        if not s1[k].isdigit():
                            break
                        val = val * 10 + int(s1[k])
                        if dfs(k + 1, j, diff + val):
                            return True
                else:
                    return dfs(i + 1, j, diff + 1)
            else:
                if s2[j].isdigit():
                    val = 0
                    for k in range(j, n2):
                        if not s2[k].isdigit():
                            break
                        val = val * 10 + int(s2[k])
                        if dfs(i, k + 1, diff - val):
                            return True
                else:
                    return dfs(i, j + 1, diff - 1)

            return False

        return dfs(0, 0, 0)
