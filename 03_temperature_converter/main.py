def c_to_f(c):
    return (c * 9/5) + 32


def f_to_c(f):
    return (f - 32) * 5/9


def c_to_k(c):
    return c + 273.15


def k_to_c(k):
    return k - 273.15


def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print('Enter a valid number')


def main():
    while True:
        print('\nTEMPERATURE CONVERTER')
        print('1. Celsius -> Fahrenheit\n2. Fahrenheit -> Celsius\n3. Celsius -> Kelvin\n4. Kelvin -> Celsius\n5. Exit')
        choice = input('Choose: ').strip()
        if choice == '5':
            break
        if choice not in {'1','2','3','4'}:
            print('Invalid')
            continue
        val = get_float('Enter temperature: ')
        if choice == '1':
            print(f'{val} C = {c_to_f(val):.2f} F')
        elif choice == '2':
            print(f'{val} F = {f_to_c(val):.2f} C')
        elif choice == '3':
            print(f'{val} C = {c_to_k(val):.2f} K')
        elif choice == '4':
            print(f'{val} K = {k_to_c(val):.2f} C')


if __name__ == '__main__':
    main()
