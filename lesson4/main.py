# user1_name = "Saba"
# user1_age = 22

# user2_name = "Giorgi"
# user2_age = 25

# def introduce(name, age):
#     print(f"My name is {name}, I am {age} years old.")


# class User:
#     def introduce(self):
#         print(f"My name is {self.name}, I am {self.age} years old.")


# class Car:
#     pass


# car1 = Car()
# car2 = Car()

# print(car1)
# print(car2)

# print(car1 is car2)

# class Car:
#     def __init__(self, brand, model, year):
#         self.brand = brand
#         self.model = model
#         self.year = year


# car1 = Car("BMW", "M4", 2024)
# car2 = Car("Toyota", "Supra", 2023)

# print(car1.brand)
# print(car2.brand)
# car1 = Car("BMW", "M4", 2024)

# car1 = Car("BMW", "M4", 2024)
# car2 = Car("Toyota", "Supra", 2023)

# class User:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

# class User:
#     platform = "Python Academy"

#     def __init__(self, name):
#         self.name = name


# user1 = User("Saba")
# user2 = User("Giorgi")

# print(user1.platform)
# print(user2.platform)
# print(User.platform)

# class User:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def introduce(self):
#         print(f"My name is {self.name}, I am {self.age} years old.")

#     def have_birthday(self):
#         self.age += 1


# user1 = User("Saba", 22)

# user1.introduce()

# user1.have_birthday()

# user1.introduce()




# class User:
#     platform = "Python Academy"

#     def __init__(self, name):
#         self.name = name

#     @classmethod
#     def change_platform(cls, new_platform):
#         cls.platform = new_platform


# user1 = User("Saba")
# user2 = User("Giorgi")

# User.change_platform("Developer Academy")

# print(user1.platform)
# print(user2.platform)




# class User:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     @classmethod
#     def from_string(cls, user_data):
#         name, age = user_data.split(",")
#         return cls(name, int(age))


# user = User.from_string("Saba,22")

# print(user.name)
# print(user.age)



# class Calculator:

#     @staticmethod
#     def add(a, b):
#         return a + b

#     @staticmethod
#     def multiply(a, b):
#         return a * b


# print(Calculator.add(10, 5))
# print(Calculator.multiply(10, 5))

#===========public attribute

# class User:
#     def __init__(self, name):
#         self.name = name


# user = User("Saba")
# print(user.name)

#=========protected atributes
# class User:
#     def __init__(self, name):
#         self._name = name

# user = User("Saba")
# print(user._name)

#===========private attributes

# class User:
#     def __init__(self, password):
#         self.__password = password
#     def check_password(self, candidate):
#         return self.__password == candidate
    
# u = User("secret123")  

# a = u.check_password("secret123")
# print(a)
# print(u._User__password)


# class BankAccount:
#     def __init__(self, balance):
#         self._balance = balance

#     @property
#     def balance(self):
#         return self._balance

# account = BankAccount(1000)

# print(account.balance)

# class BankAccount:
#     def __init__(self, balance):
#         self._balance = balance

#     @property
#     def balance(self):
#         return self._balance

#     @balance.setter
#     def balance(self, value):
#         if value < 0:
#             raise ValueError("Balance cannot be negative")

#         self._balance = value

# account = BankAccount(1000)

# account.balance = 1500

# print(account.balance)


# # Exercise 1

# class Car:
#     def __init__(self, brand, model, year):
#         self.brand = brand
#         self.model = model
#         self.year = year

#     def display_info(self):
#         print(f"{self.brand} {self.model} - {self.year}")

# car1 = Car("BMW", "M4", 2024)
# car1.display_info()

# # Exercise 2

# class Student:
#     school = "Python Academy"

#     def __init__(self, name, grade):
#         self.name = name
#         self.grade = grade

#     def introduce(self):
#         print(f"{self.name} {self.grade} {self.school}")

#     def update_grade(self, new_grade):
#         self.grade = new_grade


# student1 = Student("Saba", 90)

# student1.introduce()

# student1.update_grade(95)

# student1.introduce()

# # Exercise 3

# class Employee:
#     company = "OpenAI"

#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     @classmethod
#     def change_company(cls, new_company):
#         cls.company = new_company

#     @staticmethod
#     def is_valid_salary(salary):
#         if salary > 0:
#             return True
#         return False

# employee1 = Employee("saba", 3000)

# Employee.change_company("Google")

# print(employee1.company)
# print(Employee.is_valid_salary(3000))
# print(Employee.is_valid_salary(-3000))

# # Exercise 4

# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self.balance = balance

#     @property
#     def balance(self):
#         return self._balance

#     @balance.setter
#     def balance(self, value):
#         if value < 0:
#             raise ValueError("Balance can not be negative")

#         self._balance = value

#     def deposit(self, amount):
#         if amount <= 0:
#             raise ValueError("Deposit must be more than zero!!")
#         self.balance += amount

# account = BankAccount("saba", -1000)
# account.deposit(500)
# print(account.balance)
# account.balance = -3000
# print(account.balance)


# # Exercise 5

# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price

#     @classmethod
#     def from_string(cls, product_data):
#         name, price = product_data.split(",")
#         return cls(name, int(price))

# product = Product.from_string("Laptop,1500")

# print(product.name)
# print(product.price)


class User:
    platform = "Python Academy"

    def __init__(self, name):
        self.name = name

user1 = User("Saba")
user2 = User("Giorgi")

user1.platform = "Developer Academy"

print(user1.platform)
print(user2.platform)
print(User.platform)

