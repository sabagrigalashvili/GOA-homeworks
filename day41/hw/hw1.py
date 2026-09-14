x = open("text.txt", "w")
x.write("Hello World")
x.close()

x = open("text.txt", "r")
print(x.read())
x.close()