# 1) wb და rb

data = b"Hello World"

with open("text.txt", "wb") as file:
    file.write(data)

with open("text.txt", "rb") as file:
    print(file.read())


# 2) *args და **kwargs

def args_example(*args):
    print(args)

args_example(10, 20, 30)


def kwargs_example(**kwargs):
    print(kwargs)

kwargs_example(name="Saba", age=15)


# 3) join_wirds

def join_wirds(*args):
    return "-".join(args)

print(join_wirds("python", "javascript", "html"))


# 4) გასწორებული კოდი

header = b"hello world"

with open("text.txt", "wb") as x:
    x.write(header)


# 5) register

def register(**kwargs):
    with open("users.txt", "w") as file:
        for key, value in kwargs.items():
            file.write(f"{key}: {value}\n")


username = input("Username: ")
email = input("Email: ")
password = input("Password: ")

register(
    username=username,
    email=email,
    password=password
)


# 6) Binary ფაილის ზომა

def get_binary_file_size(filename):
    with open(filename, "rb") as file:
        data = file.read()
        return len(data)

print(get_binary_file_size("text.txt"))


# 7) ყველაზე დიდი და პატარა რიცხვი

def find_min_max(*args):
    biggest = args[0]
    smallest = args[0]

    for number in args:
        if number > biggest:
            biggest = number

        if number < smallest:
            smallest = number

    return biggest, smallest


print(find_min_max(10, 5, 20, 3, 15))