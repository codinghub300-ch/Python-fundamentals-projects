import random


def play():
    number = random.randint(1, 100)
    attempts = 0
    while True:
        attempts += 1
        try:
            guess = int(input('Guess a number between 1 and 100: '))
        except ValueError:
            print('Enter an integer')
            continue
        if guess < number:
            print('Higher')
        elif guess > number:
            print('Lower')
        else:
            print(f'Correct! Attempts: {attempts}')
            break


def main():
    print('NUMBER GUESSING GAME')
    while True:
        play()
        if input('Play again? (y/n): ').lower() != 'y':
            break


if __name__ == '__main__':
    main()
