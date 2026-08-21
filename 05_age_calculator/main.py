from datetime import datetime


def parse_date(s):
    for fmt in ('%Y-%m-%d','%d-%m-%Y','%d/%m/%Y'):
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            continue
    return None


def main():
    print('AGE CALCULATOR')
    while True:
        s = input('Enter your birth date (YYYY-MM-DD): ').strip()
        dob = parse_date(s)
        if dob:
            break
        print('Invalid format. Try YYYY-MM-DD')
    now = datetime.now()
    years = now.year - dob.year - ((now.month, now.day) < (dob.month, dob.day))
    days = (now - dob).days
    months = years * 12 + (now.month - dob.month)
    print(f'Age: {years} years (~{months} months, ~{days} days)')


if __name__ == '__main__':
    main()
