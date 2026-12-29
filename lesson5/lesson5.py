# 1. Class and object
class Student:
    def __init__(self, name, marks):   # runs when an object is created
        self.name = name               # self means this object
        self.marks = marks

    def result(self):
        return "Pass" if self.marks >= 40 else "Fail"

s = Student("Asha", 82)
print(s.name, s.result())      # Asha Pass

# 2. Encapsulation: control changes through methods
class Account:
    def __init__(self):
        self._balance = 0      # _ means "internal use"

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount

    def get_balance(self):
        return self._balance

acc = Account()
acc.deposit(500)
print(acc.get_balance())       # 500

# 3. Inheritance and polymorphism
class Animal:
    def sound(self):
        return "..."

class Dog(Animal):             # Dog inherits from Animal
    def sound(self):           # and overrides this method
        return "Woof"

class Cat(Animal):
    def sound(self):
        return "Meow"

for pet in [Dog(), Cat()]:
    print(pet.sound())         # same call, different results

