# class Animal:
#     def __init__(self, name):
#         self.name = name

#     def eat(self):
#         print(f"{self.name} is eating")

# class Dog(Animal):
#     def bark(self):
#         print(f"{self.name} says Woof!")

# class Cat(Animal):
#     def meow(self):
#         print(f"{self.name} says meow!")

# dog = Dog("Buddy")
# cat = Cat("luna")

# dog.eat()
# dog.bark()

# cat.eat()
# cat.meow()



# class Animal:
#     def make_sound(self):
#         print("Animal makes a sound.")


# class Dog(Animal):
#     def make_sound(self):
#         print("Woof!")


# class Cat(Animal):
#     def make_sound(self):
#         print("Meow!")


# dog = Dog()
# cat = Cat()

# dog.make_sound()
# cat.make_sound()


# class Animal:
#     def __init__(self, name):
#         self.name = name

#     def introduce(self):
#         print(f"My name is {self.name}.")

# class Dog(Animal):
#     def __init__(self, name, breed):
#         super().__init__(name)
#         self.breed = breed

#     def introduce(self):
#         super().introduce()
#         print(f"I am a {self.breed}")

# dog = Dog("Buddy", "Golden retriever")

# dog.introduce()

# class Dog:
#     def speak(self):
#         return "Woof!"

# class Cat:
#     def speak(self):
#         return "Meow!"

# class Cow:
#     def speak(self):
#         return "Moo!"

# animals = [
#     Dog(),
#     Cat(),
#     Cow()
# ]

# for animal in animals:
#     print(animal.speak())


# class EmailNotification:
#     def send(self):
#         print("Sending email...")


# class SMSNotification:
#     def send(self):
#         print("Sending SMS...")


# class PushNotification:
#     def send(self):
#         print("Sending push notification...")

# def notify(notification):
#     notification.send()

# notify(EmailNotification())
# notify(SMSNotification())


# class Engine():
#     def start(self):
#         print("Engine started.")

# class Car():
#     def __init__(self):
#         self.engine = Engine()

#     def start_car(self):
#         self.engine.start()
#         print("Car is ready to drive.")

# car = Car()
# car.start_car()

# class User:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age


# user = User("Saba", 22)
# print(user)




# class User:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def __str__(self):
#         return f"{self.name}, {self.age} years old"


# user = User("Saba", 22)
# print(user)




# class User:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def __repr__(self):
#         return f"User(name={self.name!r}, age={self.age!r})"


# user = User("Saba", 22)

# print(repr(user))





# class Team:
#     def __init__(self, members):
#         self.members = members

#     def __len__(self):
#         return len(self.members)


# team = Team(["Saba", "Giorgi", "Nika"])

# print(len(team))



# class User:
#     def __init__(self, name):
#         self.name = name

#     def __eq__(self, other):
#         if not isinstance(other, User):
#             return NotImplemented

#         return self.name == other.name


# user1 = User("Saba")
# user2 = User("Saba")

# print(user1 == user2)


# class Number:
#     def __init__(self, value):
#         self.value = value

#     def __add__(self, other):
#         return Number(self.value + other.value)


# num1 = Number(10)
# num2 = Number(20)

# result = num1 + num2

# print(result.value)




# class User:
#     def __init__(self, name, age, email):
#         self.name = name
#         self.age = age
#         self.email = email




# from dataclasses import dataclass

# @dataclass
# class User:
#     name: str
#     age: int
#     email: str



# from dataclasses import dataclass

# @dataclass
# class User:
#     name: str
#     age: int


# user1 = User("Saba", 22)
# user2 = User("Saba", 22)

# print(user1)
# print(user1 == user2)



# from dataclasses import dataclass, field

# @dataclass
# class User:
#     name: str
#     age: int
#     permissions: list[str] = field(default_factory=list)




# user1 = User("Saba", 22)
# user2 = User("Giorgi", 25)

# user1.permissions.append("read")

# print(user1.permissions)
# print(user2.permissions)





# from abc import ABC, abstractmethod


# class Payment(ABC):

#     @abstractmethod
#     def pay(self, amount):
#         pass


# class CreditCardPayment(Payment):
#     def pay(self, amount):
#         print(f"Paid {amount} using credit card.")


# class CashPayment(Payment):
#     def pay(self, amount):
#         print(f"Paid {amount} using cash.")


# payment1 = CreditCardPayment()
# payment2 = CashPayment()

# payment1.pay(100)
# payment2.pay(50)