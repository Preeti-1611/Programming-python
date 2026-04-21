class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(f"My name is {self.name} and marks are {self.marks}")

s1 = Student("preeti",34)
s2 = Student("priya",45)

s1.display()
s2.display()