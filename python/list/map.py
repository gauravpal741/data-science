# map() : it working on all list elements and return new object as a result
# it does not change the original list
# map(function, iteration)

list1 = [1,2,3,4,5,6,7,8,9,10] 

def calculate(a):
    return a * 2

result = list(map(calculate, list1))
print(result)