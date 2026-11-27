temperatures = [0, 10, 20, 30, 40]

result = list(map(lambda x: x * 1.8 + 32, temperatures))

for temp in result:
    print(temp)