def main():
    print('MULTIPLICATION TABLE')
    try:
        n = int(input('Number: '))
    except ValueError:
        print('Enter integer')
        return
    try:
        upto = int(input('Range (default 10): ') or '10')
    except ValueError:
        print('Enter integer')
        return
    for i in range(1, upto + 1):
        print(f'{n} x {i} = {n * i}')


if __name__ == '__main__':
    main()
