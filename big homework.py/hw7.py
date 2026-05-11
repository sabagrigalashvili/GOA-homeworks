age = int(input("seiyvane asaki: "))
card = input("gaqvs studentis barati: ")

if age < 18 and card == "ki":
    print("danazogi gaqvs!")
elif age >= 60 and card == "ara":
    print("pensioneris fasdakleba gaqvs!")
else: 
    print("fasdakleba ar gekutvnis!")