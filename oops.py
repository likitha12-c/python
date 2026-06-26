# class student:
#     def greet(self):
#         print("Hello world")
# s=student()
# s.greet()

# class operator:
#     def addition(self):
#         print("a+b")
# a=operator()
# a.arithmetic_operator()


# class student:
#     a="biriyani"
#     def food(self):
#         print(self.a)
# x=student()
# x.food()

# class Student:
#     def __init__(self, name, age, course):
#         self.x = name
#         self.y = age
#         self.z = course

#     def details(self):
#         print("Name:", self.x)
#         print("Age:", self.y)
#         print("Course:", self.z)

#         print()
# s1 = Student("Rabitha", 25, "Data Science")
# s2 = Student("Anu", 22, "Python")
# s3 = Student("Rahul", 24, "Machine Learning")

# s1.details()
# s2.details()
# s3.details()


# class Mobile:
#     def __init__(self, brand, model, price):
#         self.x = brand
#         self.y = model
#         self.z = price

#     def details(self):
#         print("brand:", self.x)
#         print("model:", self.y)
#         print("price:", self.z)
        #   print()
# m1 = Mobile("samsung", "galaxy", 75000)
# m2 = Mobile("apple","iphone", 85000)

# m1.details()
# m2.details()


# class Employee:
#     def __init__(self, emp_id, name, salary):
#         self.x = emp_id
#         self.y= name
#         self.z = salary

#     def display(self):
#         print("Employee ID:", self.x)
#         print("Name:", self.y)
#         print("Salary:", self.z)
#         print()

# e1 = Employee(101, "Anu", 30000)
# e2 = Employee(102, "Rahul", 35000)
# e3 = Employee(103, "Meera", 40000)
# e4 = Employee(104, "Arun", 45000)
# e5 = Employee(105, "Neha", 50000)

# e1.display()
# e2.display()
# e3.display()
# e4.display()
# e5.display()

# class Book:
#     def __init__(self, title, author, price):
#         self.x= title
#         self.y = author
#         self.z = price
#     def display(self):
#         print("Title:", self.x)
#         print("Author:", self.y)
#         print("Price:", self.z)
#         print()

# b1 = Book("Python Basics", "John", 450)
# b2 = Book("Data Structures", "Smith", 550)
# b3 = Book("Machine Learning", "Andrew", 700)

# b1.display()
# b2.display()
# b3.display()


# class BankAccount:
#     def __init__(self, holder_name, account_number, balance):
#         self.x = holder_name
#         self.y = account_number
#         self.z = balance
#     def display(self):
#         print("Account Holder:", self.x)
#         print("Account Number:", self.y)
#         print("Balance:", self.z)


# account1 = BankAccount("Rahul", 123456, 50000)
# account1.display()



# class Car:
#     def __init__(self, brand, model, price):
#         self.x = brand
#         self.y = model
#         self.z = price

#     def display(self):
#         print("Brand:", self.x)
#         print("Model:", self.y)
#         print("Price:", self.z)
# car1 = Car("Toyota", "Innova", 2500000)
# car2 = Car("Hyundai", "Creta", 1800000)
# car3 = Car("Honda", "City", 1500000)

# car1.display()
# print()
# car2.display()
# print()
# car3.display()

# class Patient:
#     def __init__(self, patient_name, age, disease):
#         self.x = patient_name
#         self.y = age
#         self.z = disease

#     def display(self):
#         print("patient_name):", self.x)
#         print("age:", self.y)
#         print("disease:", self.z)
# patient1 = Patient("harsha", 27,"fever")
# patient2= Patient("Harshi", 25, "vomiting")
# patient3= Patient("nimik", 30,"stomach upset")

# patient1.display()
# print()
# patient2.display()
# print()
# patient3.display()


# class MovieTicket:
#     def __init__(self, movie_name, seat_number, ticket_price):
#         self.x = movie_name
#         self.y = seat_number
#         self.z = ticket_price

#     def display(self):
#         print("Movie Name:", self.x)
#         print("Seat Number:", self.y)
#         print("Ticket Price:", self.z)
# ticket1 = MovieTicket("Leo", "A12", 250)
# ticket1.display()


# class Calculator:
#     def addition(self, a, b):
#         return a + b

#     def subtraction(self, a, b):
#         return a - b

#     def multiplication(self, a, b):
#         return a * b

#     def division(self, a, b):
#         if b == 0:
#             return "Cannot divide by zero"
#         return a / b

# calc = Calculator()
# print("Addition:", calc.addition(10, 5))
# print("Subtraction:", calc.subtraction(10, 5))
# print("Multiplication:", calc.multiplication(10, 5))
# print("Division:", calc.division(10, 5))


# class ATM:
#     def __init__(self):
#         self.balance = 0

#     def deposit(self, amount):
#         self.balance += amount
#         print(f"Deposited: {amount}")

#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#             print(f"Withdrawn: {amount}")
#         else:
#             print("Insufficient balance")

#     def check_balance(self):
#         print(f"Current Balance: {self.balance}")
# atm = ATM()
# atm.deposit(1000)
# atm.withdraw(300)
# atm.check_balance()


# class ShoppingCart:
#     def __init__(self):
#         self.cart = []

#     def add_product(self, product):
#         self.cart.append(product)
#         print(f"{product} added to cart")

#     def remove_product(self, product):
#         if product in self.cart:
#             self.cart.remove(product)
#             print(f"{product} removed from cart")
#         else:
#             print(f"{product} not found in cart")

#     def show_cart(self):
#         if self.cart:
#             print("Shopping Cart:")
#             for item in self.cart:
#                 print("-", item)
#         else:
#             print("Cart is empty")
# cart = ShoppingCart()
# cart.add_product("Laptop")
# cart.add_product("Mouse")
# cart.show_cart()
# cart.remove_product("Mouse")
# cart.show_cart()


# class Vehicle:
#     def display(self):
#         print("This is a vehicle")
# class Car(Vehicle):
#     def display(self):
#         print("Vehicle Type: Car")
# class Bike(Vehicle):
#     def display(self):
#         print("Vehicle Type: Bike")
# class Truck(Vehicle):
#     def display(self):
#         print("Vehicle Type: Truck")
# car = Car()
# bike = Bike()
# truck = Truck()

# car.display()
# bike.display()
# truck.display()


# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
# class Manager(Employee):
#     def display(self):
#         print("Designation: Manager")
#         print("Name:", self.name)
#         print("Salary:", self.salary)
# class Developer(Employee):
#     def display(self):
#         print("Designation: Developer")
#         print("Name:", self.name)
#         print("Salary:", self.salary)
# class Tester(Employee):
#     def display(self):
#         print("Designation: Tester")
#         print("Name:", self.name)
#         print("Salary:", self.salary)
# m = Manager("Rahul", 80000)
# d = Developer("Anu", 60000)
# t = Tester("Vishnu", 50000)
# m.display()
# print()
# d.display()
# print()
# t.display()


# class Person:
#     def __init__(self, name):
#         self.name = name
# class Teacher(Person):
#     def __init__(self, name, subject):
#         super().__init__(name)
#         self.subject = subject

#     def display(self):
#         print("Role: Teacher")
#         print("Name:", self.name)
#         print("Subject:", self.subject)
# class Student(Person):
#     def __init__(self, name, grade):
#         super().__init__(name)
#         self.grade = grade

#     def display(self):
#         print("Role: Student")
#         print("Name:", self.name)
#         print("Grade:", self.grade)
# teacher = Teacher("Meera", "Mathematics")
# student = Student("Arjun", "10th Standard")
# teacher.display()
# print()
# student.display()


# class parent:
#     def __init__(self,name):
#         self.name=name
# class child(parent):
#     def __init__(self, name,age):
#         super().__init__(name)
#         self.age=age
#     def display(self):
#         print("name:",self.name)
#         print("age",self.age)
# user=(child("ammu",34))
# user.display()

# class Demo:
#     def __init__(self):
#         self.x=10
#     def show(self):
#         print(self.x)
# d=Demo()
# d.show()

# class Demo:
#     def __init__(self):
#         self.public=10
#         self._protected=20
#         self.__private=30
#     def show(self):
#         print(self.public,self._protected,self.__private)
# obj=Demo()
# obj.show()
# print(obj.public)
# print(obj._protected)
# # print(obj.__private)


# from  abc import ABC, abstractmethod
# class vehicle(ABC):
#     def start(self):
#         pass
# class car(vehicle):
#     def start(self):
#         print("car is started...")
# c=car()
# c.start()

# class Animal:
#     def speak(self):
#         return"some generic sound"
# class Dog(Animal):
#     def speak(self):
#         return"Woof!"
# class Cat(Animal):
#     def speak(self):
#         return"meow!"
# animal=[Dog(),Cat(),Animal()]
# for i in animal:
#     print(i.speak())

