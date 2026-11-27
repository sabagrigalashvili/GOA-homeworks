numbers = [5, 10, 15, 20, 25, 30]

result = list(map(lambda x: x * 4, numbers))

for num in result:
    if num > 50:
        print("მეტია 50-ზე")
    else:
        print("ნაკლებია ან ტოლია 50-ის")