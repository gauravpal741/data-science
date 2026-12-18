"""
Python Control Statement :  
1. Decision CS:   if-else ,  if-elif-else, nested-if  
2. Looping CS:   for loop , while loop 
"""
"""
Grade A : 60-100 
Grade B : 45-59 
Grade C : 35-44 
Failed : below 35 
out of range : above 100 
"""
marks = int(input("enter your marks "))
if marks >= 60 and marks <= 100:
    print("Grade A")
elif marks >=45 and marks <=59:
    print("Grade B")
elif marks >=35 and marks <=44:
    print("Grade C")
elif marks<35:
    print("Failed")
else:
    print("Out of range")


    
