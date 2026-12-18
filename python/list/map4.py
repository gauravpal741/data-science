# filter() : it working on all list elements and return specific element as a result
# it does not change the original list
# filter(function, iteration)

list1 = [1,2,3,4,5,6,7,8,9,10] 
result = list(filter(lambda a: a%2==0, list1)) 
print(result)
