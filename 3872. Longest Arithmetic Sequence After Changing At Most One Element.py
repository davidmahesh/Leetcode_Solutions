class Solution:
    def longestArithmetic(self, nums):
        n = len(nums)
        right = [2] * n
        right[n - 1] = 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = right[1] + 1
        left = 1
        for i in range(1, n):
            cand = left + 1
            if i + 1 < n:
                if right[i + 1] + 1 > cand:
                    cand = right[i + 1] + 1
                diff = nums[i + 1] - nums[i - 1]
                if (diff & 1) == 0:
                    d = diff >> 1
                    l_len = left if i >= 2 and nums[i - 1] - nums[i - 2] == d else 1
                    r_len = right[i + 1] if i + 2 < n and nums[i + 2] - nums[i + 1] == d else 1
                    merged = l_len + 1 + r_len
                    if merged > cand:
                        cand = merged
            if cand > ans:
                ans = cand

            if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left += 1
            else:
                left = 2

        return ans
