Food=int(input("Enter Food:"))
Transport=int(input("Enter Transport:"))
Utilities=int(input("Enter Utilities:"))
if Food>50:
    print("You are overspending on food")
else:
    print("Utilities spending is minimal")
    print("Food:",Food)
    print("Transport:",Transport)
    print("Utilities:",Utilities)
