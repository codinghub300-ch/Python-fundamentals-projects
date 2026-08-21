import random


def winner(p, c):
    if p == c:
        return 'Tie'
    wins = {('rock','scissors'), ('scissors','paper'), ('paper','rock')}
    return 'Player' if (p,c) in wins else 'Computer'


def main():
    choices = ['rock','paper','scissors']
    score_p = score_c = 0
    print('ROCK PAPER SCISSORS')
    while True:
        p = input('Choose rock/paper/scissors (or q to quit): ').strip().lower()
        if p == 'q':
            break
        if p not in choices:
            print('Invalid')
            continue
        c = random.choice(choices)
        print(f'Computer chose {c}')
        res = winner(p,c)
        if res == 'Player':
            score_p += 1
            print('You win')
        elif res == 'Computer':
            score_c += 1
            print('Computer wins')
        else:
            print('Tie')
        print(f'Score -> You: {score_p} | Computer: {score_c}')


if __name__ == '__main__':
    main()
