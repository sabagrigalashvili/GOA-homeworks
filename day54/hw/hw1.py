def sum_all(*args):
    return sum(args)


print(sum_all(10, 20, 30, 40))

#Kwargs
def print_student_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


print_student_info(Name="giorgi", Age=15, Course=9)