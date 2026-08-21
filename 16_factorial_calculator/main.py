def main():
    print('FACTORIAL CALCULATOR')
    try:
        n = int(input('Enter non-negative integer: '))
    except ValueError:
        print('Enter integer')
        return
    if n < 0:
        print('Negative not allowed')
        return
    result = 1
    for i in range(2, n+1):
        result *= i
    print(f'{n}! = {result}')


if __name__ == '__main__':
    main()
