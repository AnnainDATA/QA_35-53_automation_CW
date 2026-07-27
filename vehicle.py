class Vehicle:
    def __init__(self, brand):
        self.brand=brand

class ElectricCar(Vehicle):
    def __init__(self,brand,battery_capacity):
        super().__init__(brand) #Супер - это конструктор родительского класса
        self.battery_capacity=battery_capacity

print("------------------unitest-assertion-------------------")
def add (a,b):
    return a+b
print(add(2,3))

assert add(2,3)==5 #ассерт - это проверка условия
print("Test passed!")

# assert add(2,3)==4
print("---------------------------------------------------------")
import unittest

class Calculator:
    def add(self,a,b):
        return a+b

class TestCalculator(unittest.TestCase):
    def test_add(self):
        calculator = Calculator()

        self.assertEqual(calculator.add(2,3),5)
