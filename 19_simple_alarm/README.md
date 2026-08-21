# Simple Alarm

A minimal alarm program that demonstrates using datetime and polling to trigger an event at a specified time.

## Description
Ask the user for an alarm time (supported formats: HH:MM or HH:MM:SS) and the program periodically checks the current time until it matches the requested alarm time, then prints an alarm message.

## Learning objectives
- Work with datetime objects and time comparisons
- Understand polling and why short sleep intervals are used for simple programs
- Handle user input parsing and basic validation

## Concepts taught
- datetime.strptime and time objects
- loops, polling, and time.sleep
- parsing and validating string input
- handling KeyboardInterrupt to cancel

## Files
- `main.py` — the simple alarm program

## How to run
From the project folder run:

```
python main.py
```

When prompted, enter the alarm time in 24-hour format (e.g., `07:30` or `19:45:00`). The program will print a confirmation and wait until the time is reached.

## Example session
```
SIMPLE ALARM
Set alarm (HH:MM): 07:30
Alarm set for 07:30:00
... (program waits) ...
ALARM!
```

## Notes and safety
- This program uses simple polling with `time.sleep(10)` in the reference implementation to reduce CPU usage. For more precise alarms, reduce the sleep interval (e.g., to 1 second) but be mindful of CPU usage.
- The script is intended for educational use only. Do not rely on it for critical scheduling.
- To cancel a waiting alarm press Ctrl+C (KeyboardInterrupt) and the program will exit gracefully.

## Troubleshooting
- If the alarm immediately triggers after setting, ensure you entered the correct time and that your system clock/timezone is correct.
- For testing, set the alarm a minute or two ahead of the current time.

## Suggested exercises
- Add a user-friendly option to specify a delay (e.g., "in 10 minutes") as an alternative to an absolute time.
- Add a repeating alarm option (daily at the same time).
- Improve the notification (e.g., multiple printed messages or system bell).