# try-ში სიიდან მითითებულ ინდექსზე ელემენტს ვიღებთ
# და 100-ს ვყოფთ ამ ელემენტზე.
# IndexError ხდება არასწორი ინდექსის დროს.
# ZeroDivisionError ხდება ნულზე გაყოფის დროს.
# finally ყოველთვის იბეჭდება.

def get_average(numbers, index):
    try:
        number = numbers[index]
        result = 100 / number
        print(result)

    except IndexError:
        print("ინდექსი არასწორია!")

    except ZeroDivisionError:
        print("ნულზე გაყოფა შეუძლებელია!")

    finally:
        print("გამოთვლა დასრულდა")


get_average([10, 20, 0, 40], 1)