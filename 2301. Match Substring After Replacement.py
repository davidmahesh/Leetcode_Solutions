from collections import defaultdict

class Solution:
    def matchReplacement(self, s, sub, mappings):
        s_pos = defaultdict(int)
        for i, ch in enumerate(s):
            s_pos[ch] |= 1 << i

        valid = defaultdict(int, s_pos)
        for old, new in mappings:
            valid[old] |= s_pos[new]

        mask = (1 << (len(s) - len(sub) + 1)) - 1
        for j, ch in enumerate(sub):
            mask &= valid[ch] >> j
            if not mask:
                return False
        return True
