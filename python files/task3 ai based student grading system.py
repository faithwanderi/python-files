name=str(input("Enter Your Name:"))
marks_1=int(input("Enter Mark 1:"))
marks_2=int(input("Enter Mark 2:"))
marks_3=int(input("Enter Mark 3:"))
average=(marks_1+marks_2+marks_3)/3

if  80<= average<=100:
    grade="A"
    comment="Excellent."
elif  70<= average <=79:
    grade="B"
    comment="very good."
elif  60<= average <=69:
    grade="c"
    comment="good."
else:
    grade="fail."
    print("improve")
    print("--AI-BASED STUDENT GRADING BASED--")
print(" Name:",name)  
print("mark1: ",marks_1)
print("mark2: ",marks_2)
print("mark3: ",marks_3)
print("average:",average)
print("grade:",grade)
print("comment:",comment)    


