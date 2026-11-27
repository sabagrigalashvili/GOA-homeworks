def safe_divide():
    try:
        num1 = float(input("შეიყვანე პირველი რიცხვი: "))
        num2 = float(input("შეიყვანე მეორე რიცხვი: "))

        result = num1 / num2

    except ZeroDivisionError:
        print("ნულზე გაყოფა არ შეიძლება!")

    except ValueError:
        print("შეიყვანეთ მხოლოდ რიცხვები!")

    else:
        print(result)


safe_divide()