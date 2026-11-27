# დავალება 1
# List Comprehension-ის დახმარებით ვინახავთ რიცხვებს 1-დან 10-მდე
numbers = [i for i in range(1, 11)]
print(numbers)

# დავალება 2
# თითოეულ რიცხვს ვამრავლებთ 3-ზე და ვინახავთ ახალ სიაში
numbers2 = [i * 3 for i in numbers]
print(numbers2)

# დავალება 3
# ვქმნით 50 რიცხვს და გამოგვაქვს მხოლოდ ის რიცხვები,
# რომლებიც 5-ზე მეტია და 7-ზე უნაშთოდ იყოფა
numbers3 = [i for i in range(1, 51) if i > 5 and i % 7 == 0]
print(numbers3)

# დავალება 4
# time მოდულით ვითვლით კოდის მუშაობის დროს
import time

start = time.time()

numbers4 = [i for i in range(1, 11)]
print(numbers4)

end = time.time()

print("კოდის მუშაობის დრო:", end - start)

# დავალება 5
# random მოდულით ვბეჭდავთ შემთხვევით რიცხვებს 1-დან 50-მდე, 5-ჯერ
print("========== დავალება 5 ==========")
import random

for i in range(5):
    print(random.randint(1, 50))