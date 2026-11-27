# try-ში ფასს და ფასდაკლებას float ტიპში გადავიყვანთ
# და ვითვლით საბოლოო ფასს.
# ValueError ხდება, თუ მომხმარებელი ტექსტს შეიყვანს.
# else-ში ვბეჭდავთ ფასდაკლებულ თანხას.

def calculate_discount():
    try:
        price = float(input("შეიყვანე ფასი: "))
        discount = float(input("შეიყვანე ფასდაკლების პროცენტი: "))

        final_price = price - (price * discount / 100)

    except ValueError:
        print("შეიყვანეთ მხოლოდ რიცხვები!")
    else:
        print("ფასდაკლებული თანხა:", final_price)


calculate_discount()