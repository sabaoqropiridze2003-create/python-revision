# def add(a, b):
#     return a + b

# def multiply(a, b):
#     return a * b

# def calculate(func, a, b):
#     return func(a, b)

# print(calculate(add, 5, 3))
# print(calculate(multiply, 5, 3))

# def outer():
#     def inner():
#         print("I am the inner function!")

#     return inner

# my_function = outer()
# my_function()


# def multiplier(number):
#     def multiply(value):
#         return value * number

#     return multiply

# double = multiplier(2)
# triple = multiplier(3)

# print(double(5))
# print(triple(5))

# def my_decorator(func):
#     def wrapper():
#         print("Before the function")

#         func()

#         print("After the function")

#     return wrapper


# def say_hello():
#     print("Hello!")


# say_hello = my_decorator(say_hello)
# say_hello()

# def greet():
#     print("Hello!")

# say_hello = greet

# say_hello()

# def my_decorator(func):
#     def wrapper():
#         print("Before the function")
#         func()
#         print("After the function")

#     return wrapper


# @my_decorator
# def say_hello():
#     print("Hello!")


# say_hello()

# def log_execution(func):
#     def wrapper():
#         print(f"Starting: {func.__name__}")
#         result = func()
#         print(f"Finished: {func.__name__}")
#         return result
#     return wrapper

# @log_execution
# def calculate():
#     return 10 + 20

# print(calculate())

# from functools import wraps

# def my_decorator(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         print("Function started")

#         result = func(*args, **kwargs)

#         print("Finction finished")
#         return result
#     return wrapper

# @my_decorator
# def add(a, b):
#     return a + b

# print(add(5,10))

# def countdown(number):
#     if number == 0:
#         print("Countdown finished")
#         return

#     print(number)
#     countdown(number-1)

# countdown(4)


# def factorial(number):
#     if number == 1:
#         return 1
#     return number * factorial(number - 1)

# print(factorial(5))


#======type hint======

# def add(a: int, b: int) -> int:
#     return a + b

# def greet(name: str) -> str:
#     return f"Hello, {name}"

# def is_adult(age: int) -> bool:
#     return age >= 18

# def calculate_sum(numbers: list[int]) -> int:
#     return sum(numbers)

# def create_user(name: str, age: int) -> dict:
#     return {
#         "name": name,
#         "age": age
#     }

# def find_user(user_id: int) -> str | None:
#     if user_id == 1:
#         return "Saba"

#     return None

# # Exercise 1

# def add(a, b):
#     return a + b

# def subtract(a, b):
#     return abs(a - b)

# def multiply(a, b):
#     return a * b

# def calculator(func, a, b):
#     return func(a,b)

# print(calculator(add, 10, 5))
# print(calculator(subtract, 10, 5))
# print(calculator(multiply, 10, 5))

# # Exercise 2

# def power_of(exponent):
#     def power(number):
#         return number ** exponent

#     return power

# square = power_of(2)
# cube = power_of(3)

# print(square(5))
# print(cube(5))

# # Exercise 3
# from functools import wraps

# def uppercase_decorator(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         result = func(*args, **kwargs)
#         return result.upper()
#     return wrapper


# @uppercase_decorator
# def greet(name, age):
#     return f"My name is {name}, I am {age} years old!"

# print(greet("saba", 22))


# # Exercise 4

# def sum_numbers(n):
#     if n == 1:
#         return 1

#     result = n + sum_numbers(n -1)
#     return result

# print(sum_numbers(5))
# print(sum_numbers(10))

# # Exercise 5

# def get_user_info(name: str, age: int, is_active: bool) -> dict:
#     return {
#         "name": name,
#         "age": age,
#         "is_active": is_active
#     }

# user = get_user_info("Saba", 22, True)
# print(user)

def repeat(times):
    def decorator(func):
        def wrapper():
            for _ in range(times):
                func()

        return wrapper

    return decorator


@repeat(3)
def say_hello():
    print("Hello!")


say_hello()