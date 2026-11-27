# try-ში სიის ყველა ელემენტს კვადრატში ვიყვანთ.
# TypeError ხდება, თუ სიაში რიცხვის ნაცვლად ტექსტია.
# else-ში ვბეჭდავთ ახალ მიღებულ სიას.

def square_elements(lst):
    try:
        new_list = []

        for number in lst:
            new_list.append(number ** 2)

    except TypeError:
        print("სია უნდა შეიცავდეს მხოლოდ რიცხვებს!")
    else:
        print("მიღებული ახალი სია:", new_list)


square_elements([2, 4, 6, 8])