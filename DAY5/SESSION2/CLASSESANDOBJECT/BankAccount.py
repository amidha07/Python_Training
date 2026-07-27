class Student:
    #DATA
    name="Bavith"
    age=22
    #METHOD
    def add(a,b):
        return a+b
# MAIN
s1=Student() #constructor (same name as class)
print(s1.age)
print(s1.name)
print(s1.add(10,20))