from collections import deque

class Solution:
    def minimumCost(self, nums, cost, k):
        total_cost = sum(cost)
        k_total = k * total_cost
        p = 0
        c = 0
        dp = 0
        q = deque([(0, 0)])

        for num, cst in zip(nums, cost):
            p += num
            c += cst

            while len(q) >= 2:
                c0, b0 = q[0]
                c1, b1 = q[1]
                if b1 - c1 * p <= b0 - c0 * p:
                    q.popleft()
                else:
                    break

            c0, b0 = q[0]
            dp = p * c + k_total + b0 - c0 * p

            b = dp - k * c
            while len(q) >= 2:
                c1, b1 = q[-2]
                c2, b2 = q[-1]
                if (b - b2) * (c2 - c1) <= (b2 - b1) * (c - c2):
                    q.pop()
                else:
                    break
            q.append((c, b))

        return dp
