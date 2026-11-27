def calculate_prices(*args):
    print("Total:", sum(args))
    print("Most expensive:", max(args))
    print("Cheapest:", min(args))
    print("Average:", sum(args) / len(args))


calculate_prices(20, 50, 10, 100, 30)