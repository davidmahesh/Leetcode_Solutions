class Cashier:

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.mp = dict(zip(products, prices))
        self.cnt = 0

    def getBill(self, product, amount):
        self.cnt += 1
        total = sum(self.mp[p] * a for p, a in zip(product, amount))
        if self.cnt % self.n == 0:
            total *= (100 - self.discount) / 100
        return total
