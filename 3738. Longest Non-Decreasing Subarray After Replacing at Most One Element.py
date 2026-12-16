class Solution:
    def longestSubarray(self, nums):
        n = len(nums)
        if n <= 2:
            return n

        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = min(n, right[0] + 1)
        left = 1
        for i in range(1, n):
            if i + 1 < n and nums[i - 1] <= nums[i + 1]:
                cand = left + 1 + right[i + 1]
                if cand > ans:
                    ans = cand
            if nums[i] >= nums[i - 1]:
                left += 1
            else:
                left = 1
            if left + 1 > ans:
                ans = left + 1 if left < n else n

        return ans
