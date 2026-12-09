def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return"Error: cannot divide by zero"
    return a / b
def show_menu():
    print("\nWelcome to my Python Calculator!")
    print("Choose an operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Quit")
    def get_numbers():
        num1 = float(input("Enter the first number"))
        num2 = float(input("Enter the second number"))
        return num1, num2
while True:
    show_menu()
    choice = input("Enter your choice (1-5): ")
    if choice == "5":
        print("Goodbye")
        break
    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice")
        continue
    try:
        num1, num2 = get_numbers
    except ValueError:
        print("Error: please enter numbers only")
        continue
    if choice == "1":
        result = add(num1, num2)
    elif choice == "2":
        result = subtract(num1, num2)
    elif choice == "3":
        result = multiply(num1, num2)
    else:
        result = divide(num1, num2)
    print("Result:", result)