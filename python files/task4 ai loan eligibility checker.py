CustomerName=str(input("Enter Customer Name:"))
Age=int(input("Enter Age:"))
Monthlyincome=int(input("Enter Monthly Income:"))
CreditScore=int(input("enter credit score:"))
if Monthlyincome>=30000 and CreditScore>=700:
    Decision="Approved"
    Reason="meets income and credit score requirements"
else:
    Decision="Rejected"
    Reason="Does not meet income and credit score reqiurements"
print("Customer name:",CustomerName)
print("Monthly income:",Monthlyincome)
print("Credit score:",CreditScore)
print("Decision:",Decision)
print("Reason:",Reason)

