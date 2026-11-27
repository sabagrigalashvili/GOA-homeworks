try:
    file = open("users.txt", "r")

except FileNotFoundError:
    print("ფაილი ვერ მოიძებნა")

else:
    print(file.read())
    file.close()

finally:
    print("პროგრამა დასრულდა")