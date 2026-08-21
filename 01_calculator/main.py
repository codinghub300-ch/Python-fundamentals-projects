def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mul(a, b):
    return a * b


def div(a, b):
    if b == 0:
        return None
    return a / b


def main():
    print("===============================")
    print("       PYTHON CALCULATOR")
    print("===============================")
    while True:
        print("\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. Modulus\n6. Exit")
        choice = input("Choose an option: ").strip()
        if choice == '6':
            print("Goodbye")
            break
        if choice not in {'1','2','3','4','5'}:
            print("Invalid choice")
            continue
        a = get_number('Enter first number: ')
        b = get_number('Enter second number: ')
        if choice == '1':
            print('Result:', add(a, b))
        elif choice == '2':
            print('Result:', sub(a, b))
        elif choice == '3':
            print('Result:', mul(a, b))
        elif choice == '4':
            if b == 0:
                print('Cannot divide by zero')
            else:
                print('Result:', div(a, b))
        elif choice == '5':
            try:
                print('Result:', int(a) % int(b))
            except Exception:
                print('Modulus requires integer-like inputs')


if __name__ == '__main__':
    main()
