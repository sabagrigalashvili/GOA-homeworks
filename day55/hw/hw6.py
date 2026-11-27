words = ["apple", "banana", "cat", "computer", "dog"]

result = list(map(lambda x: len(x), words))

for word in result:
    print(word)