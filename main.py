def greeting(name):
    return f"Hello {name}!"

print(greeting("Python"))


def multiply(a, b):
    return a * b

print(multiply(3, 4))

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

print(divide(10, 2))