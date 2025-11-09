Vehicle_Number=int(input("Enter Vehicle_Number:"))
Speed=int(input("Enter Speed in km/h:"))
if Speed <=80:
    Fine=0
    Safety_Advice="Good Speed"
elif 81<= Speed <=100:
    Fine=3000
    Safety_Advice="Slow Down"
elif 101<= Speed <=120:
    Fine=7000
    Safety_Advice="Please Slow Down You Are Overspeeding"
else:
    Fine=15000
print("Vehicle_Number:",Vehicle_Number) 
print("Speed:",Speed)
print("Fine:",Fine)
print("Safety_Advice:",Safety_Advice)

