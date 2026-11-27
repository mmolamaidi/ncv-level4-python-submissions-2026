class Product:
    VAT_RATE = 0.15

    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        if price < 0:
            raise ValueError("Price cannot be negative.")
        self.price = price

    def __str__(self):
        return f"{self.code} - {self.name}: R{self.price:.2f}"

    def calc_vat(self):
        return self.price * self.VAT_RATE

    def price_including_vat(self):
        return self.price + self.calc_vat()

    def apply_discount(self, percentage):
        discount = self.price * percentage / 100
        return self.price - discount

    # --- Direct Comparison Methods ---

    def is_expensive(self, other):
        return self.price > other.price

    def compare_price(self, other):
        if self.price > other.price:
            diff = self.price - other.price
            return f"{self.name} is more expensive than {other.name} by R{diff:.2f}."
        elif self.price < other.price:
            diff = other.price - self.price
            return f"{self.name} is cheaper than {other.name} by R{diff:.2f}."
        else:
            return f"{self.name} and {other.name} cost the exact same."


def main():
    product1 = Product("C001", "Lindt Excellence Dark Chocolate", 65.00)
    product2 = Product("C002", "Cadbury Dairy Milk Slab", 32.00)
    
    # Existing code
    print(product1)
    print(product2)
    print("VAT:", product1.calc_vat())
    print("Price including VAT:", product1.price_including_vat())
    print("Price after 10% discount:", product1.apply_discount(10))

    # Comparing the two chocolates
    print("\n--- Chocolate Price Comparison ---")
    print(f"Is {product1.name} more expensive than {product2.name}?", product1.is_expensive(product2))
    print(product1.compare_price(product2))


if __name__ == "__main__":
    main()
