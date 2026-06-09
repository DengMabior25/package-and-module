from students import add_student
from courses import add_course
from grades import add_grade
from reports import generate_student_report

def main_menu():
    while True:
        print("\n--- Student Academic System ---")
        print("1. Add New Student")
        print("2. Add New Course")
        print("3. Record a Grade")
        print("4. Generate Student Report")
        print("5. Exit")
        
        choice = input("Select an option (1-5): ").strip()
        
        if choice == "1":
            s_id = input("Enter Student ID (numbers only): ").strip()
            name = input("Enter Student Full Name: ").strip()
            add_student(s_id, name)
            
        elif choice == "2":
            c_id = input("Enter Course ID (e.g., CS101): ").strip()
            title = input("Enter Course Title: ").strip()
            add_course(c_id, title)
            
        elif choice == "3":
            s_id = input("Enter Student ID: ").strip()
            c_id = input("Enter Course ID: ").strip()
            score = input("Enter Numeric Grade: ").strip()
            add_grade(s_id, c_id, score)
            
        elif choice == "4":
            s_id = input("Enter Student ID for Report: ").strip()
            generate_student_report(s_id)
            
        elif choice == "5":
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main_menu()