def sum_manual(numbers):
    total = 0

    for number in numbers:
        total += number

    return total


print(sum_manual([5, 2, 8, 1, 9]))