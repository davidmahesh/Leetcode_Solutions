class Solution:
    def arrayChange(self, nums, operations):
        pos = {x: i for i, x in enumerate(nums)}
        for a, b in operations:
            idx = pos[a]
            nums[idx] = b
            pos[b] = idx
        return nums
