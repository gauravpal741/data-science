# reduce() : it working on all elements and return a single value as a result
# it does not change the original list
# reduce(function, iteration)
#  reduce(current_value, next_value)

from functools import reduce
cart = [100,50,200,250,150,300] 
sum = reduce(lambda a,b : a+b , cart)
print(sum)