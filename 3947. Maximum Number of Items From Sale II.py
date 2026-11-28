class Solution:
    def maximumSaleItems(self, items, budget):
        mn = min(p for _, p in items)
        mx = max(f for f, _ in items)
        cnt = [0] * (mx + 1)
        for f, _ in items:
            cnt[f] += 1

        mult = [0] * (mx + 1)
        for i in range(1, mx + 1):
            if cnt[i]:
                for j in range(i, mx + 1, i):
                    mult[i] += cnt[j]

        pairs = []
        limit = 2 * mn
        for f, p in items:
            k = mult[f] - 1
            if k > 0 and p < limit:
                pairs.append((p, k))

        pairs.sort()
        res = 0
        for p, k in pairs:
            if budget < p:
                break
            take = min(k, budget // p)
            res += take * 2
            budget -= take * p

        return res + budget // mn
