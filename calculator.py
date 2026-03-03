# Simple Calculator

def add(a,b):
    "Add two numbers"
    return a + b
def subtract(a,b):
    "Subtract b from a"
    return a - b
def multiply(a,b):
    "Multiply two numbers"
    return a * b
def divide(a,b):
    "Divide a by b"
    if b != 0:
        return a / b
    else:
        return "Error: Division by zero"
def power(a, b):
    "Raise a to the power of b"
    return a ** b

print("5 + 3 =", add(5,3))
print("10 - 4 =", subtract(10,4))
print("6 * 7 =", multiply(6,7))
print("20 / 5 =", divide(20,5))
print("2 ^ 3 =", power(2, 3))
