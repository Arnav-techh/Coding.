class student:
    print("Adding the data in the database ")
    college_name = "Medicaps University"
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = student ("AVi", 22)
print("name is: ",s1.name,"and age is :", s1.age,"and the college is : ",s1.college_name)

s2 = student ("Rahul", 21)
print("name is: ",s2.name,"and age is :", s2.age,"and the college is : ",s2.college_name)
