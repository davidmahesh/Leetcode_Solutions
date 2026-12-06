from collections import defaultdict

class Solution:
    def validArrangement(self, pairs):
        g = defaultdict(list)
        deg = defaultdict(int)
        for u, v in pairs:
            g[u].append(v)
            deg[u] += 1
            deg[v] -= 1

        start = pairs[0][0]
        for u, d in deg.items():
            if d == 1:
                start = u
                break

        st = [start]
        path = []
        while st:
            u = st[-1]
            if g[u]:
                st.append(g[u].pop())
            else:
                path.append(st.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
