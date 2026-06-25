def calculate_age(birth_year, current_year):
    diff = current_year - birth_year

    if diff == 0:
        return "You were born this year!"
    elif diff == 1:
        return "You are 1 year old."
    elif diff > 1:
        return f"You are {diff} years old."
    elif diff == -1:
        return "You will be born in 1 year."
    else:
        return f"You will be born in {abs(diff)} years."


birth = int(input("Enter your birth year: "))
current = int(input("Enter current year: "))

print(calculate_age(birth, current))