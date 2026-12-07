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

def my_decorator(func):
    def wrapper():
        print("Before the function")

        func()

        print("After the function")

    return wrapper


def say_hello():
    print("Hello!")


say_hello = my_decorator(say_hello)
say_hello()