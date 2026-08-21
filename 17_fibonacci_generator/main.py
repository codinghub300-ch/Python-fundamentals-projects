def main():
    print('FIBONACCI GENERATOR')
    try:
        n = int(input('How many numbers: '))
    except ValueError:
        print('Enter integer')
        return
    if n <= 0:
        print('Enter positive integer')
        return
    a, b = 0, 1
    seq = []
    for _ in range(n):
        seq.append(a)
        a, b = b, a + b
    print('Sequence:', ', '.join(str(x) for x in seq))


if __name__ == '__main__':
    main()
