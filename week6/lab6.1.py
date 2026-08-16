def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b == 0:
        return "Error: Division by zero"
    return a/b 
def power(a,b):
    return a**b
run = 1

while run == 1:
    print("\n--- Simple Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide") 
    print("5. Power")
    print("6. Exit")

    choice = input("Choose an operation: ")

    if choice == "6":
        print("Goodbye!")
        exit()

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == "1":
        result = add(a,b)
    elif choice == "2":
        result = subtract(a,b)
    elif choice == "3":
        result = multiply(a,b)
    elif choice == "4":
        result = divide(a,b)
    elif choice == "5":
        result = power(a,b)
    else:
        print("Invalid choice!")
        continue

    print("Result:", result)