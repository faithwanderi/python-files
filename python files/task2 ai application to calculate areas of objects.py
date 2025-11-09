#dimensions of a trapezium
A=int(input("enter a:"))
B=int(input("enter b:"))
H=int(input("enter height:"))
areaofatrapezium=0.5*(A+B)*H
#dimensions of a circle
radius=int(input("enter radius:"))
areaofacircle=3.412*radius
areaofshadedregion=areaofatrapezium-areaofacircle
print("the area of a trapezium is:",areaofatrapezium)
print("The area of a circle is:", areaofacircle)
print("area of the shaded region is:",areaofshadedregion)


