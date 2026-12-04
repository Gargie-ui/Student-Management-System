attendance = {}

def mark_attendance(roll_no, date, status):
    attendance[roll_no] = {
        "date": date,
        "status": status
    }
    print("Attendance marked successfully")

def display_attendance():
    for roll_no, details in attendance.items():
        print(roll_no, details)