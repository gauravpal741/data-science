
Win_number = 60
New_var = True
while(New_var): 
        num = int(input("Enter Number : "))
        if  num == Win_number : 
                print("Winner")
                New_var = False
        elif num > Win_number : 
                print("Very High")
        elif num < Win_number : 
                print("Very Low")
        else : 
                print("Out Of Range")

       