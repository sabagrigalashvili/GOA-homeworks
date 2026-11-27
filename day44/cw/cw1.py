try:
    file = open("text.txt", "r")
    print(file.read())
    file.close()

except:
    file = open("text.txt", "w")
    file.close()
    print("ფაილი შეიქმნა!")