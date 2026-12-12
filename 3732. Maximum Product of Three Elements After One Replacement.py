class Solution:
    def maxProduct(self, nums):
        m1 = 0
        m2 = 0
        for x in nums:
            v = -x if x < 0 else x
            if v >= m1:
                m2 = m1
                m1 = v
            elif v > m2:
                m2 = v
        return m1 * m2 * 100000
