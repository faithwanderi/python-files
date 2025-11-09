Student_Name=str(input("Enter Student_Name:"))
Admission_Number=int(input("Enter Admission_Number:"))
Meal_Type=str(input("Enter Meal_Type(Breakfast, Lunch, Super):"))
Payment_Amount=int(input("Enter Payment_Amount:"))
Card=1000
Payment_Amount += Card
if Meal_Type== "Breakfast":
    Fee=100
    Balance=Card-Fee
elif Meal_Type== "Lunch":
    Fee=200
    Balance=Card-Fee   
elif Meal_Type== "Super":
    Fee=250
    Balance=Card-Fee  
else:
     print("Invalid Choice")
print("Student_Name:",Student_Name)
print("Admission_Number:",Admission_Number)
print("Meal_Type:",Meal_Type)
print("Payment_Amount",Payment_Amount)
print("Card:",Card)
print("Fee:",Fee)
print("Balance:",Balance)

