def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def calculate(a, b, operator):
    if operator == "+":
        return add(a, b)
    elif operator == "-":
        return subtract(a, b)
    elif operator == "*":
        return multiply(a, b)
    elif operator == "/":
        return divide(a, b)
    else:
        raise ValueError("Invalid operator")


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ Invalid number. Please enter a valid number.")


def main_menu():
    print("\n=== Command Line Calculator ===")
    print("1. Perform Calculation")
    print("2. Clear")
    print("3. Exit")


def main():
    while True:
        main_menu()
        choice = input("Choose an option (1/2/3): ")

        if choice == "1":
            num1 = get_number("Enter first number: ")
            operator = input("Enter operator (+, -, *, /): ")
            num2 = get_number("Enter second number: ")

            try:
                result = calculate(num1, num2, operator)
                print(f"✅ Result: {result}")
            except ZeroDivisionError as e:
                print(f"❌ Error: {e}")
            except ValueError as e:
                print(f"❌ Error: {e}")

        elif choice == "2":
            print("🧹 Calculator cleared!")

        elif choice == "3":
            print("👋 Exiting calculator. Bye!")
            break

        else:
            print("❌ Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()