from students.students_manager import load_students
from courses.course_manager import load_courses
from grades.grade_manager import load_grades

def generate_student_report(student_id):
    """Prints a report card for a specific student."""
    students = load_students()
    courses = load_courses()
    grades = load_grades()
    
    if student_id not in students:
        print("Error: Student not found.")
        return

    print("\n==============================")
    print(f"ACADEMIC REPORT FOR: {students[student_id].upper()}")
    print(f"Student ID: {student_id}")
    print("==============================")
    
    student_grades = [g for g in grades if g["student_id"] == student_id]
    
    if not student_grades:
        print("No grade records found for this student.")
        print("==============================")
        return

    total_score = 0
    for g in student_grades:
        course_name = courses.get(g["course_id"], "Unknown Course")
        print(f"- {course_name}: {g['score']}")
        total_score += g["score"]
        
    gpa = total_score / len(student_grades)
    print("------------------------------")
    print(f"Average Grade: {gpa:.2f}")
    print("==============================\n")