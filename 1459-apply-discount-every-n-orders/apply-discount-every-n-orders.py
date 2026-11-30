class Cashier:

    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.ids_i = {id: i for i, id in enumerate(products)}
        self.customer = 0

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.customer += 1
        total = 0

        for id, amt in zip(product, amount):
            idx = self.ids_i[id]
            price = self.prices[idx]
            total += price * amt

        if self.customer == self.n:
            self.customer = 0
            return total * ((100 - self.discount) / 100)
        
        return total