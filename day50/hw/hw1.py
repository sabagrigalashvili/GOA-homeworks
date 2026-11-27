try:
    name = input("შეიყვანე სახელი: ")
    surname = input("შეიყვანე გვარი: ")
    age = int(input("შეიყვანე ასაკი: "))

    num1 = float(input("შეიყვანე პირველი რიცხვი: "))
    num2 = float(input("შეიყვანე მეორე რიცხვი: "))

    result = num1 / num2

    print("სახელი:", name)
    print("გვარი:", surname)
    print("ასაკი:", age)
    print("გაყოფის შედეგი:", result)

except ValueError:
    print("შეიყვანე სწორი მონაცემები!")

except ZeroDivisionError:
    print("ნულზე გაყოფა არ შეიძლება!")

finally:
    print("პროგრამა დასრულდა!")