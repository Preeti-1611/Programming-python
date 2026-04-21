class Animal:
    def sound(self):
        print("animal makes sound")
    
class Dog(Animal):
    def bark(self):
        print("dog barks")
    


a1  = Animal()
d1 = Dog()


a1.sound()
d1.bark()
