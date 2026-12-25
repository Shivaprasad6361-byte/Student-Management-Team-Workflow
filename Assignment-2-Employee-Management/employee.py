
employees = []


def add_employee():
    print("\n--- Add Employee ---")

    emp_id = input("Enter Employee ID: ").strip()
    name = input("Enter Employee Name: ").strip()
    designation = input("Enter Designation: ").strip()
    department = input("Enter Department: ").strip()

    if not emp_id or not name or not designation or not department:
        print("All employee details are required!")
        return

    for emp in employees:
        if emp["id"] == emp_id:
            print("Employee ID already exists!")
            return

    employee = {
        "id": emp_id,
        "name": name,
        "designation": designation,
        "department": department
    }

    employees.append(employee)
    print("Employee added successfully!")


def display_employees():
    print("\n--- Employee List ---")

    if not employees:
        print("No employees found.")
        return

    for emp in employees:
        print("Employee ID:", emp["id"])
        print("Name:", emp["name"])
        print("Designation:", emp["designation"])
        print("Department:", emp["department"])
        print("----------------------")


def search_employee():
    emp_id = input("Enter Employee ID to search: ").strip()

    for emp in employees:
        if emp["id"] == emp_id:
            print("Employee found:", emp)
            return

    print("Employee not found.")
