# student.py - student record management

students = {}


def add_student(roll_no, name, branch, year):
    if roll_no in students:
        print("Student with roll no", roll_no, "already exists.")
        return
    if year not in (1, 2, 3, 4):
        print("Year must be between 1 and 4.")
        return
    students[roll_no] = {"name": name, "branch": branch, "year": year}
    print("Added:", name)


def display_students():
    if not students:
        print("No students found.")
        return
    for roll_no, info in students.items():
        print(roll_no, "|", info["name"], "|", info["branch"], "| Year", info["year"])


def update_student(roll_no, name=None, branch=None, year=None):
    if roll_no not in students:
        print("No student with roll no", roll_no)
        return
    if name:
        students[roll_no]["name"] = name
    if branch:
        students[roll_no]["branch"] = branch
    if year:
        students[roll_no]["year"] = year
    print("Updated roll no", roll_no)


def delete_student(roll_no):
    if students.pop(roll_no, None):
        print("Deleted roll no", roll_no)
    else:
        print("No student with roll no", roll_no)

def register_student(roll_no, name, branch, year):
    add_student(roll_no, name, branch, year)
    print("Student registered successfully:", name)
