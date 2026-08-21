import random


def main():
    print('COIN TOSS SIMULATOR')
    while True:
        try:
            times = int(input('How many tosses? '))
        except ValueError:
            print('Enter integer')
            continue
        heads = tails = 0
        for _ in range(times):
            if random.choice([True, False]):
                heads += 1
            else:
                tails += 1
        print(f'Heads: {heads} | Tails: {tails}')
        if input('Do another simulation? (y/n): ').lower() != 'y':
            break


if __name__ == '__main__':
    main()
