Temperature=int(input("Enter Temperature:"))
if Temperature <15:
    Advice="Its cold-Wear a jacket."
elif 15<= Temperature <=25:
    Advice="The weather is pleasant-enjoy your day."
else:
    Advice="its hot-stay hydrated." 
print("Tempearature:",Temperature)    
print("Advice:",Advice)   