cno = int(input("enter contact number "))
if cno == 12345:
    otp = int(input("enter otp"))
    if otp == 100:
        print("Valid cno and otp")
    else:
        print("Invalid otp")
else:
    print("invalid cno")

    
