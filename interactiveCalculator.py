# Interactive Calculator and Unit Converter

def get_number(message):
    while True:
        try:
            number = float(input(message))
            return number
        except ValueError:
            print("Please enter a valid number.")


def calculator():
    print("\n** Basic Calculator **")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    while True:
        choice = input("Choose an operation (1-4): ")

        if choice in ["1", "2", "3", "4"]:
            break
        else:
            print("Invalid choice. Try again.")

    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")

    if choice == "1":
        print("Result:", num1 + num2)

    elif choice == "2":
        print("Result:", num1 - num2)

    elif choice == "3":
        print("Result:", num1 * num2)

    elif choice == "4":
        if num2 == 0:
            print("Cannot divide by zero.")
        else:
            print("Result:", num1 / num2)


def unit_converter():
    print("\n** Unit Converter **")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")

    while True:
        choice = input("Choose conversion (1-4): ")

        if choice in ["1", "2", "3", "4"]:
            break
        else:
            print("Invalid choice. Try again.")

    value = get_number("Enter value: ")

    if choice == "1":
        print("Miles:", value * 0.621371)

    elif choice == "2":
        print("Kilometers:", value / 0.621371)

    elif choice == "3":
        print("Fahrenheit:", (value * 9/5) + 32)

    elif choice == "4":
        print("Celsius:", (value - 32) * 5/9)


def currency_converter():
    print("\n** Currency Converter **")
    print("1. INR to USD")
    print("2. USD to INR")

    while True:
        choice = input("Choose conversion (1-2): ")

        if choice in ["1", "2"]:
            break
        else:
            print("Invalid choice. Try again.")

    amount = get_number("Enter amount: ")
    rate = get_number("Enter current USD to INR exchange rate: ")

    if rate <= 0:
        print("Exchange rate must be greater than zero.")
        return

    if choice == "1":
        print("Amount in USD:", amount / rate)

    elif choice == "2":
        print("Amount in INR:", amount * rate)


# Main menu

print("   INTERACTIVE CALCULATOR & UNIT CONVERTER")


while True:
    print("\nMain Menu")
    print("1. Calculator")
    print("2. Unit Converter")
    print("3. Currency Converter")
    print("4. Exit")

    option = input("Enter your choice (1-4): ")

    if option == "1":
        calculator()

    elif option == "2":
        unit_converter()

    elif option == "3":
        currency_converter()

    elif option == "4":
        print("\nThank you!!")
        print("Have a nice day!")
        break

    else:
        print("Invalid option. Please select again.")
