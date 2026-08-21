import time


def main():
    print('COUNTDOWN TIMER')
    try:
        secs = int(input('Seconds: '))
    except ValueError:
        print('Enter integer')
        return
    while secs > 0:
        print(f'Time left: {secs} seconds', end='\r')
        time.sleep(1)
        secs -= 1
    print('\nTime is up!')


if __name__ == '__main__':
    main()
