def get_positive_float(prompt):
    while True:
        try:
            v = float(input(prompt))
            if v <= 0:
                print('Value must be > 0')
                continue
            return v
        except ValueError:
            print('Enter a number')


def calculate_bmi(weight, height):
    return weight / (height ** 2)


def category(bmi):
    if bmi < 18.5:
        return 'Underweight'
    if bmi < 25:
        return 'Normal weight'
    if bmi < 30:
        return 'Overweight'
    return 'Obesity'


def main():
    print('BMI CALCULATOR')
    w = get_positive_float('Weight (kg): ')
    h = get_positive_float('Height (m): ')
    bmi = calculate_bmi(w, h)
    print(f'BMI: {bmi:.2f} -> {category(bmi)}')


if __name__ == '__main__':
    main()
