import math

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

def mod(a, b):
    return a % b

def power(a, b):
    return a ** b

def square(a):
    return a * a

def sqrt(a):
    return math.sqrt(a)

def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact


while True:
    print("\n*** CALCULATOR ***")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Square")
    print("8. Square Root")
    print("9. Factorial")
    print("10. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 10:
        print("Calculator Closed")
        break

    if choice <= 6:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

    elif choice == 7 or choice == 8 or choice == 9:
        a = int(input("Enter a number: "))

    if choice == 1:
        print("Answer =", add(a, b))
    elif choice == 2:
        print("Answer =", sub(a, b))
    elif choice == 3:
        print("Answer =", mul(a, b))
    elif choice == 4:
        print("Answer =", div(a, b))
    elif choice == 5:
        print("Answer =", mod(a, b))
    elif choice == 6:
        print("Answer =", power(a, b))
    elif choice == 7:
        print("Answer =", square(a))
    elif choice == 8:
        print("Answer =", sqrt(a))
    elif choice == 9:
        print("Answer =", factorial(a))
    else:
        print("Invalid Choice")
