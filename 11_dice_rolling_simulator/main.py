import random


def roll_dice(sides=6):
    return random.randint(1, sides)


def main():
    print('DICE ROLLING SIMULATOR')
    while True:
        try:
            n = int(input('How many dice to roll (1): ') or '1')
        except ValueError:
            print('Enter integer')
            continue
        sides = 6
        results = [roll_dice(sides) for _ in range(n)]
        print('Results:', ', '.join(str(r) for r in results))
        if input('Roll again? (y/n): ').lower() != 'y':
            break


if __name__ == '__main__':
    main()
