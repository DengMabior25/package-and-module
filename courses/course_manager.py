import os

FILE_PATH = os.path.join("data", "courses.txt")

def load_courses():
    """Reads courses from the file into a dictionary."""
    courses = {}
    if not os.path.exists(FILE_PATH):
        return courses
    
    with open(FILE_PATH, "r") as f:
        for line in f:
            if line.strip():
                c_id, title = line.strip().split(",")
                courses[c_id] = title
    return courses

def add_course(course_id, title):
    """Adds a new course to the file."""
    courses = load_courses()
    if course_id in courses:
        print("Error: Course ID already exists.")
        return False
    
    with open(FILE_PATH, "a") as f:
        f.write(f"{course_id},{title}\n")
    print(f"Course '{title}' added successfully.")
    return True