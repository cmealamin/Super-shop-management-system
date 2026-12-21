from data import students_dic, DEFAULT_MESSAGE, find_student, get_student_identity

# FUNCTION: Display all students
def display_students():
    if not students_dic:
        print("No student records available.")
        return

    print("\n========== STUDENT LIST ==========")

    for student in students_dic:
        identity = get_student_identity(student)

        print(
            f"ID: {identity[0]} | "
            f"Name: {identity[1]} | "
            f"Department: "
            f"{student.get('department', DEFAULT_MESSAGE)} | "
            f"Marks: {student.get('marks', DEFAULT_MESSAGE)}"
        )
