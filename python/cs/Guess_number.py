limit = 1

Win_number = 60
while(limit < 6): 
        num = int(input("Enter Number : "))
        if  num == Win_number : 
                print("Winner")
                limit = 6
        elif num > Win_number : 
                print("Very High")
        elif num < Win_number : 
                print("Very Low")
        else : 
                print("Out Of Range")

        limit += 1