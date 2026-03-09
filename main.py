def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

print("Welcome to Simple Calculator")
print("1 - Add")
print("2 - Subtract")

choice = input("Choose operation: ")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if choice == "1":
    print("Result:", add(a, b))
elif choice == "2":
    print("Result:", subtract(a, b))