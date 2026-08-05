

def get_float_input(prompt):
    user_input = input(prompt).strip()
    if not user_input:
        print("Invalid input: please enter a number.")
        return None

    try:
        return float(user_input)
    except ValueError:
        print("Invalid input: please enter a valid numeric value.")
        return None


def get_input_number():
    return get_float_input("Enter a number to generate its multiplication table: ")


def print_multiplication_table(value):
    print(f"Multiplication table for {value:g}:")
    for i in range(1, 11):
        product = i * value
        print(f"{i} X {value:g} = {product:g}")


def multiplication_calculator():
    print("Multiplication calculator")
    x = get_float_input("Enter the first number: ")
    if x is None:
        return

    y = get_float_input("Enter the second number: ")
    if y is None:
        return

    product = x * y
    print(f"{x:g} * {y:g} = {product:g}")


def main():
    print("Choose an option:\n1) Multiplication table\n2) Multiplication calculator")
    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        number = get_input_number()
        if number is None:
            exit(1)
        print_multiplication_table(number)
    elif choice == "2":
        multiplication_calculator()
    else:
        print("Invalid choice. Please enter 1 or 2.")
        exit(1)


if __name__ == "__main__":
    main()
