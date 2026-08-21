import random


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print('Enter integer')


def main():
    print('RANDOM NUMBER GENERATOR')
    while True:
        lo = get_int('Minimum value: ')
        hi = get_int('Maximum value: ')
        if lo > hi:
            print('Minimum must not be greater than maximum')
            continue
        print('Random:', random.randint(lo, hi))
        if input('Generate another? (y/n): ').lower() != 'y':
            break


if __name__ == '__main__':
    main()
