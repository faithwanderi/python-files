import cmath
A=float(input("Enter A:"))
B=float(input("Enter B:"))
C=float(input("Enter C:"))
D= cmath.sqrt(B**2-4*A*C)
x1=(-B+D) / (2*A)
x2=(-B-D) / (2*A)
print("The Solutions Are:",x1, "or",x2)

