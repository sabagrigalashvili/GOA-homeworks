def minimum(numbers):
    smallest = numbers[0]

    for number in numbers:
        if number < smallest:
            smallest = number

    return smallest


print(minimum([5, 2, 8, 1, 9]))