age = int(input("seiyvane asaki: "))  # asaki 10-ze naklebia
weight = int(input("seiyvane wona: "))

if age < 10:
    if weight < 20:
        print("wona dabalia")
    elif weight <=40:
        print("wona normaluria")
    else:
        print("wona magalia")


#asaki 10-17 mdea
elif age >=10 and age <=17:
    if weight < 40:
        print("wona dabalia")
    elif weight <= 65:
        print("wona normaluria")
    else:
        print("wona magalia")

# tu asaki 18-ze metia
else:
    if weight < 50:
        print("wona dabalia")
    elif weight <= 90:
        print("wona normaluria")
    else:
        print("wona magalia")