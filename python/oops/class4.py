class Student:
   
    def __init__(self, given_name, given_age):
        self.name = given_name
        self.age = given_age 

    def __init__(self):
                print("testing")
    def getdetail(self):
        print(self.name, self.age)

s1 = Student()
s2 = Student("admin1", 21)

