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

def validate_user():
    pass


def save_user():
    pass


def send_notification():
    pass


def register_user():
    validate_user()
    save_user()
    send_notification()