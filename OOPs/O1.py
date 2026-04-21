class Student():
    def __init__(self,name,age):
        self.name=name
        self.age = age

    def show(self):
        print(f"My name is {self.name},{self.age}")


s1 = Student("preeti",34)

s1.show()