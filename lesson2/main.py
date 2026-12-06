# #Positional-only parameters use /

# def calculate(a, b, /):
#     return a + b


# print(calculate(10, 20))       # Works
# # print(calculate(a=10, b=20)) # TypeError
# #Everything before / must be supplied positionally

# #Keyword-only parameters use *

# def create_account(username, *, is_admin=False):
#     print(username, is_admin)


# create_account("Saba", is_admin=True)  # Works
# # create_account("Saba", True)        # TypeError
# #Everything after * must be supplied by keyword.

# def add_item(item, items=[]):
#     items.append(item)
#     return items


# print(add_item("Apple"))
# print(add_item("Banana"))
# print(add_item("Orange"))


# def add_item(item, items=None):
#     if items is None:
#         items = []

#     items.append(item)

#     return items


# print(add_item("Apple"))
# print(add_item("Banana"))
# print(add_item("Orange"))

# def calculate(a, b):
#     total = a + b
#     difference = a - b
#     product = a * b

#     return total, difference, product


# # result = calculate(10, 5)

# # print(result)

# total, difference, product = calculate(10, 5)

# print(total)
# print(difference)
# print(product)


# counter = 0


# def increase():
#     global counter
#     counter = 10


# increase()

# print(counter)


# def outer():
#     counter = 0

#     def inner():
#         nonlocal counter
#         counter += 1

#     inner()
#     inner()

#     print(counter)


# outer()

# def multiply(a, b):
#     result = a * b
#     return result


# def calculate():
#     number1 = 10
#     number2 = 5

#     result = multiply(number1, number2)

#     print(result)


# calculate()

# def validate_user():
#     pass


# def save_user():
#     pass


# def send_notification():
#     pass


# def register_user():
#     validate_user()
#     save_user()
#     send_notification()

# # Exercise 1

# def introduce(name, age, profession):
#     print(f"My name is {name}, I am {age} years old and i am a {profession}")

# introduce("saba", 22, "developer")
# introduce(name="giorgi", age=24, profession="builder")

# # Exercise 2

# def calculate_price(price, discount=10):
#     final_price = price - price*discount/100
#     return final_price

# print(calculate_price(100))
# print(calculate_price(100,20))


# # Exercise 3

# def analyze_numbers(a, b):
#     total = a + b

#     difference = abs(a - b)

#     product = a * b

#     return total, difference, product

# total, difference, product = analyze_numbers(20, 5)
# print("Sum:", total)
# print("Difference:", difference)
# print("Product:", product)

# # Exercise 4

# message = "Global message"

# def outer():
#     message = "Outer message"

#     def inner():
#         message = "Inner message"
#         print(message)

#     inner()
#     print(message)

# outer()

# print(message)

# #1. 1 - inner message, 2 - outer message, 3 - global message
# #2. because there is 3 message variable and each function has its own message variable so global variable is overwriten in each function
# #inner is executed first then outer and at last the print(message) that is the reason for this sequence.


# message = "Global message"

# def outer():
#     message = "Outer message"

#     def inner():
#         nonlocal message
#         message = "Modified outer message"
#         print(message)

#     inner()
#     print(message)

# outer()

# print(message)

# # Exercise 5

# def create_user(name, age=18, role="user", active=True, permissions=None):
#     return {
#         "name": name,
#         "age": age,
#         "role": role,
#         "active": active,
#         "permissions": list(permissions) if permissions is not None else []
#     }

# user1 = create_user("Saba")
# user2 = create_user("John", 25, "admin", False, ["read", "write"])
# print(user1)
# print(user2)

def modify_list(items):
    items.append(4)
    items = [10, 20]
    items.append(30)
    return items


numbers = [1, 2, 3]

result = modify_list(numbers)

print(numbers)
print(result)