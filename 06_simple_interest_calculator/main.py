def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print('Enter a valid number')


def main():
    print('SIMPLE INTEREST CALCULATOR')
    p = get_float('Principal: ')
    r = get_float('Interest rate (%%): ')
    t = get_float('Time (years): ')
    si = (p * r * t) / 100.0
    total = p + si
    print(f'Simple Interest: {si:.2f}')
    print(f'Total Amount: {total:.2f}')


if __name__ == '__main__':
    main()
