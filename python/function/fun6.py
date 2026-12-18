# function return 

def fun1():
    return fun2

def fun2():
    print("fun2 called")    
    
print(fun1()())


