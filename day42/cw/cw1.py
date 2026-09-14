# 1. საშუალო არითმეტიკულის გამოთვლა sum()-ის გარეშე

def avg_numbers(*args):
    if len(args) == 0:
        return 0
    total = 0
    for num in args:
        total += num
    return total / len(args)

print(avg_numbers(10, 20, 30, 40))


# 2. პროფილის დაბეჭდვა **kwargs-ის გამოყენებით

def print_profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_profile(username="alex99", role="admin", status="active")


# 3. სურათის კოპირება rb და wb რეჟიმებით

with open("image.png", "rb") as file:
    data = file.read()
with open("image_copy.png", "wb") as file:
    file.write(data)


# 4. რას დაბეჭდავს?

def iff(*args, **kwargs):
    if type(args) == tuple:
        print("args is tuple")
    elif type(kwargs) == tuple:
        print("kwargs is tuple")


iff(1, role="admin")

# პასუხი:
# args is tuple