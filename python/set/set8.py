myset = {10,20,50,30,40,90}
newset = myset.copy() # shallow copy
newset.update({10, 100})
print(myset, newset)