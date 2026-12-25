
departments = []


def add_department():
    print("\n--- Add Department ---")

    dept_id = input("Enter Department ID: ").strip()
    dept_name = input("Enter Department Name: ").strip()

    if not dept_id or not dept_name:
        print("Department ID and name are required!")
        return

    for dept in departments:
        if dept["id"] == dept_id:
            print("Department ID already exists!")
            return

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
