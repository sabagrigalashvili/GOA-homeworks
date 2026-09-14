file = open("word.txt", "r")

text = file.read()
print("სიმბოლოების რაოდენობა:", len(text))

file.close()

file = open("word.txt", "r")

lines = file.readlines()
print("სტრიქონების რაოდენობა:", len(lines))

file.close()