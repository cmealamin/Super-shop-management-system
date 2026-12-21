from data import students_dic, DEFAULT_MESSAGE, find_student, get_student_identity

# FUNCTION: Update student marks
def update_marks():
    student_id = input("Enter Student ID: ").strip()
    student = find_student(student_id)

    if student is None:
        print(DEFAULT_MESSAGE)
        return

    try:
        marks = float(input("Enter New Marks (0-100): "))

        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    student["marks"] = marks
    print("Marks updated successfully!")