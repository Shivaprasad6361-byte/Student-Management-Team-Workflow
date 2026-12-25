
departments = []


def add_department():
    print("\n--- Add Department ---")

    dept_id = input("Enter Department ID: ")
    dept_name = input("Enter Department Name: ")

    department = {
        "id": dept_id,
        "name": dept_name
    }

    departments.append(department)
    print("Department added successfully!")


def display_departments():
    print("\n--- Department List ---")

    if not departments:
        print("No departments found.")
        return

    for dept in departments:
        print("Department ID:", dept["id"])
        print("Department Name:", dept["name"])
        print("----------------------")
