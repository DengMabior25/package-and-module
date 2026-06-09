import os
from students.validation import validate_student_id
from courses.course_manager import load_courses

FILE_PATH = os.path.join("data", "grades.txt")

def load_grades():
    """Reads grades from the file into a list of dictionaries."""
    grades = []
    if not os.path.exists(FILE_PATH):
        return grades
    
    with open(FILE_PATH, "r") as f:
        for line in f:
            if line.strip():
                s_id, c_id, score = line.strip().split(",")
                grades.append({
                    "student_id": s_id,
                    "course_id": c_id,
                    "score": float(score)
                })
    return grades

def add_grade(student_id, course_id, score):
    """Validates data and saves a grade entry."""
    if not validate_student_id(student_id):
        return False
    
    try:
        score_num = float(score)
        if not (0 <= score_num <= 100):
            print("Error: Score must be between 0 and 100.")
            return False
    except ValueError:
        print("Error: Score must be a number.")
        return False

    courses = load_courses()
    if course_id not in courses:
        print("Error: Course ID does not exist.")
        return False

    with open(FILE_PATH, "a") as f:
        f.write(f"{student_id},{course_id},{score_num}\n")
    print("Grade added successfully.")
    return True