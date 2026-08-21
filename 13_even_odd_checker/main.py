def main():
    print('EVEN / ODD CHECKER')
    while True:
        s = input('Enter an integer (or q to quit): ').strip()
        if s.lower() == 'q':
            break
        try:
            n = int(s)
        except ValueError:
            print('Enter an integer')
            continue
        print('Even' if n % 2 == 0 else 'Odd')


if __name__ == '__main__':
    main()
