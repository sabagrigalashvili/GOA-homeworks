emails = [
    "luka@gmail.com",
    "nika@yahoo.com",
    "testgmail.com",
    "saba@gmail.com",
    "giorgi@outlook.com",
    "ana@gmail"
]

filtered_emails = list(filter(lambda email: "@" in email and email.endswith(".com"), emails))

print(filtered_emails)