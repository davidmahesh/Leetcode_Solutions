class Solution:
    def subArrayRanges(self, nums):
        n = len(nums)
        ans = 0

        stk = []
        for i in range(n + 1):
            cur = nums[i] if i < n else None
            while stk and (cur is None or nums[stk[-1]] >= cur):
                mid = stk.pop()
                left = stk[-1] if stk else -1
                ans -= nums[mid] * (mid - left) * (i - mid)
            stk.append(i)

        stk.clear()
        for i in range(n + 1):
            cur = nums[i] if i < n else None
            while stk and (cur is None or nums[stk[-1]] <= cur):
                mid = stk.pop()
                left = stk[-1] if stk else -1
                ans += nums[mid] * (mid - left) * (i - mid)
            stk.append(i)

        return ans
