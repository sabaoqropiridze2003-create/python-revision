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


class Engine():
    def start(self):
        print("Engine started.")

class Car():
    def __init__(self):
        self.engine = Engine()

    def start_car(self):
        self.engine.start()
        print("Car is ready to drive.")

car = Car()
car.start_car()