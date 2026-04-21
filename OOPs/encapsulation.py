class Student:
    def __init__(self,name,marks):
        self.name = name
        self.__marks= marks

    def get_marks(self):
        return self.__marks
    
s= Student("Alice", 85)

print(s.name)  # Output: Alice
print(s.get_marks())  # Output: 85