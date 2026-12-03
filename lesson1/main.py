# a = [1, 2, 3]
# b = a

# b.append(4)

# print(a)
# print(b)

# print(id(a))
# print(id(b))

#######deep copy##########

# import copy

# original = [[1, 2], [3, 4]]

# copied = copy.deepcopy(original)

# copied[0].append(99)

# print(original)
# print(copied)

########################
# users = ["Saba", "John", "Alex"]

# user_ids = {name: index for index, name in enumerate(users,start=1)}
# print(user_ids)


#=============================================
# def create_user(**kwargs):
#     name = kwargs.get("name")
#     role = kwargs.get("role")

#     print(f"{name} has role {role}")

# create_user(name="Saba", role="admin")

# def configure_model(model_name, **settings):
#     print(model_name)
#     print(settings)


# configure_model(
#     "gemini",
#     temperature=0.7,
#     max_tokens=1000
# )

#============exercises===============

# Exercise 1

numbers = [10, 15, 20, 25, 30, 35, 40]

print(numbers[:3])
print(numbers[-2:])
print(numbers[::-1])
newlist = [num for num in numbers if num % 10 == 0]

# Exercise 2

user = {
    "name": "Saba",
    "age": 22,
    "role": "admin",
    "active": True
}

print(user["name"])
user["role"] = "developer"
user["email"] = ""
phone = user.get("phone", "this value does not exist")

for key, value in user.items():
    print(key, value)


# Exercise 3

a = [1, 2, 3]
b = a

c = a.copy()

b.append(4)
c.append(5)

print(a)
print(b)
print(c)

#a and b are identical because they refer to same list so if you change b you are also changing a,
# but c makes a kopy of the list so changing c does not affect other variables and the other way around.

# Exercise 4

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even = [num for num in numbers if num % 2 == 0]
print(even)

square_odd = [num ** 2 for num in numbers if num % 2 != 0]
print(square_odd)

square_dict = {num: num ** 2 for num in numbers}
print(square_dict)

# Exercise 5

def user_profile(**kwargs):
    for key, value in kwargs.items():
        print(key, value)

user_profile(
    name="Saba",
    age=22,
    profession="Python Developer"
)

def calculate_average(*args):
    if not args:
        return 0
    return sum(args) / len(args)

print(calculate_average(10,2,30))
