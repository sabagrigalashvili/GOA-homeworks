def calculate_product(*args):
    result = 1
    for num in args:
        result *= num
    return result

print(calculate_product(2, 3, 4))