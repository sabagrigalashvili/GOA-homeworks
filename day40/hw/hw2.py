#Homework 4

# სიაში შეიძლება დუბლიკატი ელემენტები იყოს,
# ხოლო set დუბლიკატებს ავტომატურად შლის.

words = ["apple", "banana", "apple", "orange", "banana", "kiwi"]

words_set = set(words)

print("სიის სიგრძე:", len(words))
print("სიმრავლის სიგრძე:", len(words_set))

# სიის სიგრძეა 6, რადგან apple და banana ორჯერ გვხვდება.
# set-ის სიგრძეა 4, რადგან დუბლიკატები წაიშალა.