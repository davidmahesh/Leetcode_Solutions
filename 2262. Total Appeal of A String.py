class Solution:
    def appealSum(self, s):
        last = {}
        cur = 0
        ans = 0
        for i, ch in enumerate(s):
            cur += i - last.get(ch, -1)
            last[ch] = i
            ans += cur
        return ans
