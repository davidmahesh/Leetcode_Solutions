class Solution:
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                l = i - v
                if l < 0:
                    l = 0
                r = i + v + 1
                if r > n:
                    r = n
                diff[l] += 1
                diff[r] -= 1

        ans = 0
        cover = 0
        skip_until = -1
        for i in range(n):
            cover += diff[i]
            if i > skip_until and cover == 0:
                ans += 1
                skip_until = i + 2

        return ans
