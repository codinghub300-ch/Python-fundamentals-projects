def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print('Enter a valid number')


def main():
    print('TIP CALCULATOR')
    bill = get_float('Bill amount: ')
    tip_pct = get_float('Tip percent (e.g. 15): ')
    people = int(get_float('Number of people: '))
    tip_amount = bill * (tip_pct / 100.0)
    total = bill + tip_amount
    per_person = total / people if people > 0 else total
    print(f'Tip: {tip_amount:.2f} | Total: {total:.2f} | Per person: {per_person:.2f}')


if __name__ == '__main__':
    main()
