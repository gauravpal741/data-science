class Student:
    # class attributes  / properties / data member / variable 
    id = 0
    name = ""
    age  = 0 

    # method #setter 
    def setuser(self, given_id, given_name, given_age):
         # here, self.id is a instance variable 
         self.id = given_id
         self.name = given_name
         self.age = given_age

    def getuser(self):
        print("Id", self.id)
        print("Name", self.name)
        print("Age", self.age)

# object creation   
s1 = Student()
# s1 is a refrence  to Student instance 
s1.setuser(101, "admin", 30)
s1.getuser()