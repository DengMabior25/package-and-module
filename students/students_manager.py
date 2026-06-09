import os
from students.validation import validate_student_id

FILE_PATH = os.path.join("data", "students.txt")

def load_students():
    """Reads students from the file into a dictionary."""
    students = {}
    if not os.path.exists(FILE_PATH):
        return students
    
    with open(FILE_PATH, "r") as f:
        for line in f:
            if line.strip():
                s_id, name = line.strip().split(",")
                students[s_id] = name
    return students

def add_student(student_id, name):
    """Validates and adds a new student to the file."""
    if not validate_student_id(student_id):
        return False
    
    students = load_students()
    if student_id in students:
        print("Error: Student ID already exists.")
        return False
    
    with open(FILE_PATH, "a") as f:
        f.write(f"{student_id},{name}\n")
    print(f"Student '{name}' added successfully.")
    return True