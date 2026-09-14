# {"abc"} ქმნის set-ს, რომელშიც არის ერთი ელემენტი: "abc"
# set("abc") კი სტრინგის თითოეულ სიმბოლოს ცალკე ელემენტად აქცევს.

a = {"abc"}
b = set("abc")

print(a)
print(b)

#Homework 2

# b = {} არის dictionary (dict) და არა ცარიელი set.
# ცარიელი set-ის შესაქმნელად ვიყენებთ set()-ს.

b = {}
print(type(b))

empty_set = set()
print(type(empty_set))

#Homework 3

# discard() ელემენტის არარსებობის შემთხვევაში შეცდომას არ იწვევს.
# remove() კი ელემენტის არარსებობის შემთხვევაში KeyError-ს იწვევს.

numbers = {1, 2, 3}

numbers.discard(5)  # შეცდომა არ იქნება
print(numbers)

# numbers.remove(5)  # გამოიწვევს KeyError-ს