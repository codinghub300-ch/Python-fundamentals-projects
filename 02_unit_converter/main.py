def km_to_miles(km):
    return km * 0.621371


def miles_to_km(miles):
    return miles / 0.621371


def kg_to_lbs(kg):
    return kg * 2.20462


def lbs_to_kg(lbs):
    return lbs / 2.20462


def m_to_ft(m):
    return m * 3.28084


def ft_to_m(ft):
    return ft / 3.28084


def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print('Enter a valid number')


def main():
    menu = {
        '1': ('Kilometers -> Miles', km_to_miles),
        '2': ('Miles -> Kilometers', miles_to_km),
        '3': ('Kilograms -> Pounds', kg_to_lbs),
        '4': ('Pounds -> Kilograms', lbs_to_kg),
        '5': ('Meters -> Feet', m_to_ft),
        '6': ('Feet -> Meters', ft_to_m)
    }
    while True:
        print('\nUNIT CONVERTER')
        for k, v in menu.items():
            print(f"{k}. {v[0]}")
        print('7. Exit')
        choice = input('Choose: ').strip()
        if choice == '7':
            break
        if choice not in menu:
            print('Invalid')
            continue
        value = get_float('Enter value to convert: ')
        name, func = menu[choice]
        print(f"{value} -> {func(value)}")


if __name__ == '__main__':
    main()
