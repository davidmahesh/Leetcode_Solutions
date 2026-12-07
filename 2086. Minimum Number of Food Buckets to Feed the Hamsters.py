class Solution:
    def minimumBuckets(self, hamsters):
        n = len(hamsters)
        last = -2
        ans = 0
        for i, c in enumerate(hamsters):
            if c == 'H':
                if last == i - 1:
                    continue
                if i + 1 < n and hamsters[i + 1] == '.':
                    last = i + 1
                    ans += 1
                elif i > 0 and hamsters[i - 1] == '.':
                    last = i - 1
                    ans += 1
                else:
                    return -1
        return ans
