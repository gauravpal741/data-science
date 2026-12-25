try:
    a = int(input("enter number1 "))
    b = int(input("enter number2 "))
except:
    print("Enter only number")
try:
    print(a/b)
except ZeroDivisionError:
    print("Can not divide by zero")

