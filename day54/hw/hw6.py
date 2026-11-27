file = open("my_notes.txt", "rb")

content = file.read(10)

print(content)

file.close()