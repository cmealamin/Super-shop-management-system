from data import students_dic, DEFAULT_MESSAGE, find_student, get_student_identity

# FUNCTION: Generate report
def generate_report():
    if not students_dic:
        print("No records available for the report.")
        return

    total_marks = sum(
        student.get("marks", 0)
        for student in students_dic
    )

    average_marks = total_marks / len(students_dic)

    # SET: Count unique departments
    departments = {
        student["department"]
        for student in students_dic
        if student.get("department")
    }

    print("\n========== STUDENT REPORT ==========")
    print("Total Students:", len(students_dic))
    print("Total Departments:", len(departments))
    print(f"Average Marks: {average_marks:.2f}")

    top_student = max(
        students_dic,
        key=lambda student: student.get("marks", 0)
    )

    print("Top Student:", top_student["name"])
    print("Top Marks:", top_student["marks"])


