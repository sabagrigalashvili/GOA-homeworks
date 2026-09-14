file = open("my_notes.txt", "w")

file.write("Harry Potter\n")
file.write("Minecraft Movie\n")
file.write("Spider-Man\n")

file.close()

file = open("my_notes.txt", "r")

print(file.readline(),)
print(file.readline(),)

file.close()