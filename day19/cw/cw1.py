#dictionary

person1 ={
# key - value
"name" : "saxeli",
"age" : 60,
"gender" : "male",
"height" : 185
}

#print(person1)
# print(
#    person1['name']
#)
#print(person1['age'])

#person1['age'] = 30
#print(person1)

#person1.pop()
#print(person1)

for key in person1.keys():
    print(key)

for value in person1.values():
    print(value)

for key, value in person1.items():
    print(key, '-', str(value))