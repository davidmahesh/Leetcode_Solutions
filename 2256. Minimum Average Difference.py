class Solution:
    def minimumAverageDifference(self, nums):
        n = len(nums)
        total = sum(nums)
        left = 0
        best = 10**18
        ans = 0
        for i, x in enumerate(nums):
            left += x
            a = left // (i + 1)
            b = (total - left) // (n - i - 1) if i + 1 < n else 0
            diff = abs(a - b)
            if diff < best:
                best = diff
                ans = i
        return ans
