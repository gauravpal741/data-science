try:
    a = int(input("enter number1 "))
    b = int(input("enter number2 "))
    print(a/b)
except ValueError:
    print("Enter only number")
except ZeroDivisionError:
    print("Can not divide by zero")

