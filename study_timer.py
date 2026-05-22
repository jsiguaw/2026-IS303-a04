"""
Joel Siguaw
IS 303 - A04

Study Timer
This program logs study sessions with subject, duration, and date, then shows statistics

Inputs:
- Collect subjects (string)
- Collect valid duration in mins (float)

Processes:
- get_valid_float(prompt): keeps asking until user enters a valid number (try/except)
- get_valid_int(prompt, minimum): keeps asking until user enters a valid int above minimum
- log_session: dictionary
- calculate_total_subjects(sessions): calculates a list of total subjects
- calculate_total_time(sessions): calculates total time studied
- calculate_busiest_subject(sessions): calculates the subject with the most time spent
- display_summary(date, total_sessions, total_subjects, total_time_studied, busiest_subject): prints formated summary

Outputs:
- Display Summary
    - Date: May 21, 2026
    - Total sessions logged: 3
    - Subjects studied: Math, Science, History
    - Total time studied: 120 minutes
    - Busiest subject: Math (60 minutes)
"""

import datetime

today = datetime.date.today()
date_formatted = today.strftime("%B %d, %Y")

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
                 print(f"Input must be a valid whole number at least {minimum}.")
        except ValueError:
            print(f"Input must be a valid whole number at least {minimum}.")

def log_session():
    subject = input("What subject did you study? ").strip().title()
    duration = get_valid_int("How long did you study? (mins): ")
    return {"Subject": subject, "Duration": duration}

def calculate_total_time(sessions):
    total = 0
    for session in sessions:
        total += session["Duration"]
    return total

def calculate_total_subjects(sessions):
    subjects = []
    for session in sessions:
        if session["Subject"] not in subjects:
            subjects.append(session["Subject"])
    return subjects

def calculate_busiest_subject(sessions):
    busiest_subject = None
    for session in sessions:
        if busiest_subject is None or session["Duration"] > busiest_subject["Duration"]:
            busiest_subject = session
    return busiest_subject

def display_summary(date_formatted, total_sessions, total_subjects, total_time_studied, buisiest_subject):
    print(f"--- Session Summary ---")
    print(f"Date: {date_formatted}")
    print(f"Total sessions logged: {total_sessions}")
    print(f"Subjects studied: {', '.join(total_subjects)}")
    print(f"Total time studied: {total_time_studied} mins")
    print(f"Buisiest subject: {buisiest_subject['Subject']} ({buisiest_subject['Duration']} mins)")

# Main

# Inputs
sessions = []
another = "yes"
while another == "yes":
    session = log_session()
    sessions.append(session)
    another = input("Would you like to log another session? (yes/no): ").lower().strip()

# Processes
total_sessions = len(sessions)
total_subjects = calculate_total_subjects(sessions)
total_time_studied = calculate_total_time(sessions)
buisiest_subject = calculate_busiest_subject(sessions)

# Outputs
display_summary(date_formatted, total_sessions, total_subjects, total_time_studied, buisiest_subject)