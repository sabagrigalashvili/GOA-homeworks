#Homework 6

numbers = set()
numbers.update([10, 20, 30, 40, 50])

# ვამატებთ კიდევ რამდენიმე რიცხვს.
# 30 უკვე არსებობს, ამიტომ მეორედ არ დაემატება.
numbers.update([30, 60, 70])

# ვშლით 20-ს.
numbers.discard(20)

# pop() შლის შემთხვევით ელემენტს.
numbers.pop()

print("საბოლოო სიმრავლე:", numbers)
print("სიგრძე:", len(numbers))