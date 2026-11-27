# try-ში ტექსტიდან მითითებულ პოზიციაზე ასოს ვიღებთ.
# IndexError-ის შემთხვევაში ვბეჭდავთ, რომ ასეთი პოზიცია არ არსებობს.
# else-ში ვბეჭდავთ, რომ ასო წარმატებით ამოიღო.

def get_char(text, position):
    try:
        return text[position]
    except IndexError:
        print("ასეთი პოზიცია ტექსტში არ არსებობს!")
    else:
        print("ასო წარმატებით ამოიღო!")


print(get_char("Javascript", 3))