# try-ში მომხმარებლის შეყვანილ ფერს სიმრავლიდან ვშლით.
# KeyError ხდება მაშინ, როცა ასეთი ფერი სიმრავლეში არ არის.
# finally ყოველთვის დაბეჭდავს, რომ ოპერაცია დასრულდა.

colors = {"red", "green", "blue"}

try:
    color = input("შეიყვანე ფერი: ")
    colors.remove(color)
except KeyError:
    print("ასეთი ფერი სიმრავლეში არ არის!")
finally:
    print("ოპერაცია დასრულდა")