products = ["Phone", "Laptop", "Tablet", "Mouse"]
prices = [500, 2000, 800, 50]

for product, price in zip(products, prices):
    print(f"{product} costs {price} GEL")