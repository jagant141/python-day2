def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Division by zero is not allowed."


print("\nCalculator")

num1 = float(input("Enter First Number: "))
num2 = float(input("Enter Second Number: "))

print("""
1. Add
2. Subtract
3. Multiply
4. Divide
""")

choice = int(input("Choose Operation: "))

if choice == 1:
    print("Result:", add(num1, num2))
elif choice == 2:
    print("Result:", subtract(num1, num2))
elif choice == 3:
    print("Result:", multiply(num1, num2))
elif choice == 4:
    print("Result:", divide(num1, num2))
else:
    print("Invalid Choice")