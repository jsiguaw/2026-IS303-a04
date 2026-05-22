"""
Joel Siguaw
IS 303 - A04

Tip Calculator
This program calculates a tip and splits the bill amon a group.

Inputs:
- Collect valid bill amount (float)
- Collect valid tip amount (int, default 20%)
- Collect number of people spliting the bill (int)

Processes:
- get_valid_float(prompt): keeps asking until user enters a valid number (try/except)
- get_valid_int(prompt, minimum): keeps asking until user enters a valid int above minimum
- calculate_tip(bill, tip_percent): returns the tip amount
- calculate_split(total, num_people): returns each person's share
- display_summary(bill, tip, total, per_person): prints formatted receipt

Outputs:
- Display a summary of (2 decimal places when applicable )
    - Bill amount
    - Tip amount
    - Total
    - Total per-person
"""

import math

def get_valid_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Input must be a number.")

def get_valid_int(prompt, minimum):
    while True:
        try:
            value = int(input(prompt))
            if value >= minimum:
                return value
            else:
                print(f"Input must be a whole number at least {minimum}.")
        except ValueError:
            print(f"Input must be a whole number at least {minimum}.")

def calculate_tip(bill, tip_percent=20):
    value = bill * tip_percent/100
    return value

def calculate_split(total, num_people):
    value = math.ceil((total / num_people) * 100) / 100
    return value

def display_summary(bill, tip, total, per_person):
    print("--- Bill Summary ---")
    print(f"Bill amount: ${bill:.2f}")
    print(f"Tip total: ${tip:.2f}")
    print(f"Total: ${total:.2f}")
    print(f"Total per-person: ${per_person:.2f}")

# Main

# Inputs
bill = get_valid_float("What is the bill amount?: ")
tip_percent = get_valid_int("What is the tip percent?: ", 0)
num_people = get_valid_int("What is the number of people in your party?: ", 1)

# Processes
tip = calculate_tip(bill, tip_percent)
total = bill + tip
per_person = calculate_split(total, num_people)

# Outputs
display_summary(bill, tip, total, per_person)