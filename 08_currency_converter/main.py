RATES = {
    'USD': 1.0,
    'EUR': 0.93,
    'GBP': 0.80,
    'EGP': 31.0
}


def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print('Enter a number')


def main():
    print('Note: Rates are static examples and not live')
    cur_list = ', '.join(RATES.keys())
    while True:
        print(f'Available: {cur_list}')
        src = input('From (e.g. USD): ').strip().upper()
        dst = input('To (e.g. EUR): ').strip().upper()
        if src not in RATES or dst not in RATES:
            print('Invalid currency')
            continue
        amt = get_float('Amount: ')
        # convert via USD base
        usd = amt / RATES[src]
        out = usd * RATES[dst]
        print(f'{amt} {src} = {out:.2f} {dst}')
        if input('Convert another? (y/n): ').lower() != 'y':
            break


if __name__ == '__main__':
    main()
