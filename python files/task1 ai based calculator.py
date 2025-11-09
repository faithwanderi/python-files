print("J: Allowance is 5000")
print("K: Allowance is 5500")
print("L: Allowance is 6000")
print("M: Allowance is 6500")
Payroll_Number=int(input("Enter Payroll_Number:"))
Name=str(input("Enter Your Name:"))
Gender=str(input("enter your gender:"))
Job_Group=str(input("Enter Your Job Group:"))
Basic_Salary=int(input("Enter Your Basic Salary:"))
House_Allowance=int(input("Enter Your House_Allowance:"))
Gross_Pay=Basic_Salary + House_Allowance
Taxes=0.12*Basic_Salary
Netpay=Gross_Pay-Taxes
print("Payroll_Number:",Payroll_Number)
print("Name:",Name)
print("Gender:",Gender)
print("Job_Group:",Job_Group)
print("Basic_Salary:",Basic_Salary)
print("House_Allowance:",House_Allowance)
print("Gross_Pay:",Gross_Pay)
print("Taxes:",Taxes)
print("Netpay:",Netpay)




