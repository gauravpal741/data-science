class Student:
    def __init__(self, given_name, given_age):
        self.name = given_name
        self.age = given_age 

    def getdetail(self):
        print(self.name, self.age)

s1 = Student("admin", 20)
s2 = Student("admin1", 21)
s1.getdetail()
s2.getdetail()
