
import json
import os

FILE_NAME = "students.json"


def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


students = load_students()


def add_student():
    name = input("Enter student name: ")
    student_id = input("Enter student ID: ")

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    student = {
        "name": name,
        "id": student_id
    }

    students.append(student)

    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

    print("Student registered successfully!")


def display_students():
    print("\n--- Student List ---")

    if not students:
        print("No students registered.")
        return

    for student in students:
        print("Name:", student["name"])
        print("ID:", student["id"])
        print("--------------------")
