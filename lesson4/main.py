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

# class User:
#     def __init__(self, name):
#         self.name = name


# user = User("Saba")
# print(user.name)
