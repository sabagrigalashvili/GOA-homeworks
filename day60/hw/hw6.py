def check_numbers(*args):
    # for ციკლით ვამოწმებთ თითოეულ რიცხვს
    for num in args:
        if num % 2 == 0:
            print(num, "Even")
        else:
            print(num, "Odd")


check_numbers(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)