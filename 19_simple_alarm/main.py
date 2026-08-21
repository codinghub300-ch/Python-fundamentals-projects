import time
from datetime import datetime


def parse_time(s):
    for fmt in ('%H:%M', '%H:%M:%S'):
        try:
            t = datetime.strptime(s, fmt).time()
            return t
        except ValueError:
            continue
    return None


def main():
    print('SIMPLE ALARM')
    while True:
        s = input('Set alarm (HH:MM): ').strip()
        t = parse_time(s)
        if t:
            break
        print('Invalid format')
    print('Alarm set for', t)
    try:
        while True:
            now = datetime.now().time()
            if now.hour == t.hour and now.minute == t.minute:
                print('\nALARM!')
                break
            time.sleep(10)
    except KeyboardInterrupt:
        print('\nCancelled')


if __name__ == '__main__':
    main()
