class Student:
    pass #заготовка
student1=Student()
student2=Student()

print(student1)
print(student2)
print(student1 is student2)
print("-----------------------------------------------")
print("-----------------------------------------------")


class Dog:
    pass
class Car:
    pass

my_dog=Dog()
my_car=Car()
print(type(my_dog)) #посмотреть к какому классу относится обьект
print(type(my_car))
print("-----------------------------------------------")
print("-----------------------------------------------")


class Book:
    pass

book1 = Book()
book1.title = "Clean Code"
book1.pages=464

book2 = Book()
book2.title = "1984"
book2.pages=328

print(book1.title, "-", book1.pages, "pages")
print(book2.title, "-", book2.pages, "pages")
print("-----------------------------------------------")

class Student1:
    def __init__(self,name,age):
        self.name=name
        self.age=age
student1=Student1("Anna",20)
student2=Student1("Bob",35)

print(student1.name, student1.age)
print(student2.name, student2.age)
print("-----------------------------------------------")

class Dog:
    def __init__(self, name):
        self.name=name
    def bark(self):
        return f"{self.name} says:Woof!"
    def sleep(self):
        return f"{self.name} is sleeping"
dog1=Dog("Rex")
dog2=Dog("Max")
print(dog1.bark())
print(dog2.sleep())
print("-----------------------------------------------")

class Calculator:
    def __init__(self):
        self.result=0

    def add(self,number):
        self.result+=number
        return self.result

    def reset(self):
        self.result = 0

calc=Calculator()
print(calc.add(5))
print(calc.add(10))
calc.reset()
print(calc.result)
print("-----------------------------------------------")

class Dog2:
    species="Canis familiaris" # аттрибут класса

    def __init__(self,name):
        self.name=name # аттрибут экземпляра
dog2=Dog2("Bobby")
dog3=Dog2("Ocean")

print(dog2.species, dog2.name)
print(dog3.species, dog3.name)

Dog2.species="Wolf"
print(dog2.species, dog2.name)
print(dog3.species, dog3.name)
print("-----------------------------------------------")

class Animal:
    def __init__(self,name):
        self.name=name

    def make_sound(self):
        return "..."

class Dog(Animal):
    def make_sound(self):
        return "Woof!"
class Cat(Animal):
    def make_sound(self):
        return "Meow!"

dog = Dog("Rex")
cat = Cat("Whiskers")

print(dog.name, "says:", dog.make_sound())
print(cat.name, "says:", cat.make_sound())

class Fish(Animal):
    pass

fish = Fish("Nemo")
print(fish.name, "says:", fish.make_sound())