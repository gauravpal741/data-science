amount = 10000
def deposite(given_amount):
    global amount
    if(given_amount < 0):
        raise ValueError("Amount must be greater then 0")
    #amount += given_amount
    #return amount

user_amount = int(input("enter amount "))
print(deposite(user_amount))


