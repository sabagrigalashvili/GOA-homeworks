numbers = set()

numbers.add(15)
numbers.add(7)
numbers.add(30)

numbers_tuple = tuple(numbers)

print("Tuple:", numbers_tuple)
print(max(numbers_tuple))
print(min(numbers_tuple))
print(max(numbers_tuple) + min(numbers_tuple))