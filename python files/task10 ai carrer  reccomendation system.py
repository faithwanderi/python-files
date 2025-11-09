Name=str(input("Enter Your Name:"))
Preffered_Subject=str(input("Enter Your Preffered Subject(Math, Science, Art, Bussiness, Homescience):"))
if Preffered_Subject=="Math":
    Career="Data Analyst or Engineer"
elif Preffered_Subject=="Science":
    Career="Lab_Technician or Researcher"    
elif Preffered_Subject=="Art":
    Career="Designer or Animator"        
elif Preffered_Subject=="Business":
    Career="Marketer or Accountant"        
elif Preffered_Subject==" Home Science":
    Career="Catering or Accomodation"   
else:
    Career="Invalid!! Please choose a valid subject" 
print("Name:",Name)
print("Preffered_Subject:",Preffered_Subject)
print("Career:",Career)
        
