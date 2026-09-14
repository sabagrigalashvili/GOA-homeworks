# 5. Sorting and slicing
# Sort prices from highest to lowest.
# Print the 3 most expensive prices.
# Check if the original list changed.

prices = [120, 45, 300, 85, 10, 500, 210]

sorted_prices = sorted(prices, reverse=True)

print(sorted_prices)
print(sorted_prices[:3])
print(prices)