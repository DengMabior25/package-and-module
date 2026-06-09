def validate_student_id(student_id):
    """Checks if the student ID is a valid number."""
    if not student_id.isdigit():
        print("Error: Student ID must contain only numbers.")
        return False
    return True