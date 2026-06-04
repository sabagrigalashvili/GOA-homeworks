def maximum(numbers):
    biggest = numbers[0]

    for number in numbers:
        if number > biggest:
            biggest = number

    return biggest


print(maximum([5, 2, 8, 1, 9]))