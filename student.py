students = []

def add_student():
    name = input("Enter student name: ")
    student_id = input("Enter student ID: ")
    students.append({"id": student_id, "name": name})
    print("Student registered successfully!")

def display_students():
    print("\n--- Student List ---")
    if not students:
        print("No students registered.")
    for student in students:
        print(f"ID: {student['id']} | Name: {student['name']}")
