# map() : it working on all list elements and return new object as a result
# it does not change the original list
# map(function, iteration)

list1 = [1,2,3,4,5,6,7,8,9,10] 
result = list(map(lambda a: a*2, list1))
print(result)

# [2,4,6,7,]