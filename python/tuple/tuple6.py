mytuple = (10,20,10)
# convert into list 
mylist = list(mytuple)
mylist.append(100)
mytuple = tuple(mylist)
print(mytuple)
