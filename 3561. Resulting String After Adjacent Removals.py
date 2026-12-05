class Solution:
    def resultingString(self, s):
        stk = []
        for ch in s:
            if stk and abs(ord(stk[-1]) - ord(ch)) in (1, 25):
                stk.pop()
            else:
                stk.append(ch)
        return "".join(stk)
