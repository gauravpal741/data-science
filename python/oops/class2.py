class Student:
    # class attributes  / properties / data member / variable 
    id = 0
    name = ""
    age  = 0 


# object creation   
s1 = Student()
#s2 = Student()
#s1.id = 20
#print(s1.id)
# print(id(s1))
# print(id(s2))

s2 = s1
print(s1 is s2)
