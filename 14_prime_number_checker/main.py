def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def main():
    print('PRIME CHECKER')
    while True:
        s = input('Enter integer (q to quit): ').strip()
        if s.lower() == 'q':
            break
        try:
            n = int(s)
        except ValueError:
            print('Enter integer')
            continue
        print('Prime' if is_prime(n) else 'Not prime')


if __name__ == '__main__':
    main()
