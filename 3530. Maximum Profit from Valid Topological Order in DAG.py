from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:
            return sum(i * val for i, val in enumerate(sorted(score), 1))

        pre = [0] * n
        post = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u
            post[u] |= 1 << v

        conn = [i for i in range(n) if pre[i] or post[i]]
        iso = sorted(score[i] for i in range(n) if not (pre[i] or post[i]))

        m, c = len(conn), len(iso)
        remap = {u: i for i, u in enumerate(conn)}
        m_pre = [0] * m
        adj = [[] for _ in range(m)]
        for u, v in edges:
            ru, rv = remap[u], remap[v]
            m_pre[rv] |= 1 << ru
            adj[ru].append(rv)

        m_score = [score[u] for u in conn]
        full = (1 << m) - 1
        free_order = sorted(range(m), key=m_score.__getitem__)
        free_scores = [m_score[w] for w in free_order]

        init_avail = 0
        for u in range(m):
            if m_pre[u] == 0:
                init_avail |= 1 << u

        # dp[mask] = [max_profit, avail_mask, taken_iso_count]
        # Within a layer, taken_iso_count == (pos - 1) - mask.bit_count().
        dp = {0: [0, init_avail, 0]}
        ans = 0

        for pos in range(1, n + 1):
            if not dp:
                break
            ndp = {}
            for mask, state in dp.items():
                prof, avail, taken = state
                if (mask | avail) == full:
                    val = prof
                    p = pos
                    i, j = 0, taken
                    while i < m and j < c:
                        if (mask >> free_order[i]) & 1:
                            i += 1
                        elif free_scores[i] <= iso[j]:
                            val += free_scores[i] * p
                            p += 1
                            i += 1
                        else:
                            val += iso[j] * p
                            p += 1
                            j += 1
                    while i < m:
                        if not ((mask >> free_order[i]) & 1):
                            val += free_scores[i] * p
                            p += 1
                        i += 1
                    while j < c:
                        val += iso[j] * p
                        p += 1
                        j += 1
                    if val > ans:
                        ans = val
                    continue

                if taken < c:
                    nprof = prof + iso[taken] * pos
                    old = ndp.get(mask)
                    if old is None:
                        ndp[mask] = [nprof, avail, taken + 1]
                    elif nprof > old[0]:
                        old[0] = nprof

                rem = avail
                while rem:
                    bit = rem & -rem
                    rem ^= bit
                    u = bit.bit_length() - 1
                    nmask = mask | bit
                    nprof = prof + m_score[u] * pos
                    old = ndp.get(nmask)
                    if old is None:
                        na = avail ^ bit
                        for v in adj[u]:
                            if (nmask & m_pre[v]) == m_pre[v]:
                                na |= 1 << v
                        ndp[nmask] = [nprof, na, taken]
                    elif nprof > old[0]:
                        old[0] = nprof
            dp = ndp

        return ans
