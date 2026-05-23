products = []

print("[product list]")
print("1. add product")
print("2. remove product")
print("3. show products count")

choice = input("Choose: ")
if choice == "1":
    product = input("enter product: ")
    products.append(product)
    print(products)

elif choice == "2":
    product = input("enter product: ")
    if product in products:
        products.remove(product)
        print(products)
    else:
        print("product not found")
elif choice == "3":
    print("products count:", len(products))
else:
    print("invalid choice")


