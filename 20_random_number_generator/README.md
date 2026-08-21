# Random Number Generator

Generate random integers within a user-specified inclusive range. Validates input and allows repeated generation.

## Description
Prompt the user for minimum and maximum integer values and print a random integer between them (inclusive). The program validates that the minimum is not greater than the maximum and supports repeated runs.

## Learning objectives
- Use the `random` module to produce random numbers
- Validate numeric input and handle invalid ranges
- Build a simple interactive CLI loop

## Concepts taught
- random.randint
- input parsing and validation
- looping and user-controlled repetition

## Files
- `main.py` — main program

## How to run
From the project folder run:

```
python main.py
```

Follow the prompts to enter minimum and maximum values.

## Example session
```
RANDOM NUMBER GENERATOR
Minimum value: 1
Maximum value: 10
Random: 7
Generate another? (y/n): y
Minimum value: 50
Maximum value: 60
Random: 54
```

## Notes and tips
- If you need reproducible results for testing, you can seed the random module (e.g., `random.seed(0)`) before generating numbers — this is an advanced extension and not in the beginner script.
- The program currently expects integer inputs; to allow floats, convert inputs to `float` and use `random.uniform`.

## Troubleshooting
- If you accidentally enter a minimum greater than the maximum, the program will ask again until a valid range is provided.

## Suggested exercises
- Add an option to generate multiple random numbers at once and show basic statistics (min, max, mean).
- Allow the user to choose whether numbers should be unique (sampling without replacement) when generating multiple values.