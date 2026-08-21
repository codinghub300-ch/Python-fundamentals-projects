# Countdown Timer

Simple, beginner-friendly countdown timer that demonstrates the time module and basic loop control.

## Description
Enter a duration in seconds and the program counts down, updating the display each second until the timer completes and shows a completion message.

## Learning objectives
- Understand the time module and how sleep works
- Practice writing loops that update over time
- Learn simple CLI input handling and basic validation

## Concepts taught
- time.sleep()
- while loops
- simple CLI output and formatting
- input validation and error messages

## Files
- `main.py` — the countdown timer implementation

## How to run
Open a terminal in this folder and run:

```
python main.py
```

Then enter the countdown duration in seconds when prompted.

## Example session
```
COUNTDOWN TIMER
Seconds: 5
Time left: 5 seconds
Time left: 4 seconds
Time left: 3 seconds
Time left: 2 seconds
Time left: 1 seconds
Time is up!
```

## Notes and tips
- The program uses blocking sleep (time.sleep). This is intentional for clarity in beginner lessons.
- The printed "Time left" line updates every second; depending on the terminal it may overwrite or print new lines.

## Troubleshooting
- If the program refuses non-integer input, enter a whole number. To allow fractional seconds, the code can be modified to accept floats and use smaller sleep intervals.
- To stop a running countdown early press Ctrl+C (KeyboardInterrupt).

## Suggested small exercises
- Modify the program to accept minutes and seconds (e.g., MM:SS format).
- Add an audible alert using the system bell (print('\a')) or play a short sound (optional, outside the standard library).
- Show minutes:seconds formatting for longer durations.