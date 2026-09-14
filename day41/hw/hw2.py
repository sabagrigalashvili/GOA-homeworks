file = open("todo.txt", "a")

for i in range(3):
    task = input("შეიყვანე დავალება: ")
    file.write(task + "\n")

file.close()

print("ყველა ჩანაწერი შენახულია!")