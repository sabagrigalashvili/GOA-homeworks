g = [1,2,3,4,5,6,7,8,9,13,12,14]
a = (1,2,3,4,5,6,7,8,9,13,12,14)
k = {1,2,3,4,5,6,7,8,9,13,12,14}

print(a.__sizeof__())
print(k.__sizeof__())


a = (9,) #rata iyos cortaje

d = tuple((1,2,3))
print(d)


a = (1,2)
b = (3,4)
print(a+b)

f = list((1,2,3,4,5,6,7,))
z = list(f)
z.append(5)
print(z)