from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):
        gid = m
        for i in range(n):
            if group[i] == -1:
                group[i] = gid
                gid += 1

        item_adj = [[] for _ in range(n)]
        item_indeg = [0] * n
        grp_adj = [[] for _ in range(gid)]
        grp_indeg = [0] * gid

        for i in range(n):
            gi = group[i]
            for prev in beforeItems[i]:
                item_adj[prev].append(i)
                item_indeg[i] += 1
                gp = group[prev]
                if gp != gi:
                    grp_adj[gp].append(gi)
                    grp_indeg[gi] += 1

        def topo(adj, indeg):
            q = deque(i for i, d in enumerate(indeg) if d == 0)
            res = []
            while q:
                cur = q.popleft()
                res.append(cur)
                for nxt in adj[cur]:
                    indeg[nxt] -= 1
                    if indeg[nxt] == 0:
                        q.append(nxt)
            return res if len(res) == len(adj) else []

        grp_order = topo(grp_adj, grp_indeg)
        if not grp_order:
            return []

        item_order = topo(item_adj, item_indeg)
        if not item_order:
            return []

        buckets = [[] for _ in range(gid)]
        for item in item_order:
            buckets[group[item]].append(item)

        ans = []
        for g in grp_order:
            ans.extend(buckets[g])
        return ans
