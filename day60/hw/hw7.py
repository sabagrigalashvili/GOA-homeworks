def check_grade():
    grade = int(input("Enter your grade (0-100): "))

    match grade:
        case grade if 90 <= grade <= 100:
            print("Excellent")

        case grade if 70 <= grade <= 89:
            print("Good")

        case grade if 50 <= grade <= 69:
            print("Average")

        case grade if 0 <= grade <= 49:
            print("Failed")

        case _:
            print("Invalid grade")


check_grade()