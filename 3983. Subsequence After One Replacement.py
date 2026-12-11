class Solution:
    def canMakeSubsequence(self, s, t):
        n, m = len(s), len(t)
        if n > m:
            return False

        pref = [m + 1] * (n + 1)
        pref[0] = 0
        j = 0
        for i, ch in enumerate(s):
            while j < m and t[j] != ch:
                j += 1
            if j == m:
                break
            j += 1
            pref[i + 1] = j

        if pref[n] <= m:
            return True

        suff = [-1] * (n + 1)
        suff[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            ch = s[i]
            while j >= 0 and t[j] != ch:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1

        for i in range(n):
            if pref[i] + 1 <= suff[i + 1]:
                return True

        return False
