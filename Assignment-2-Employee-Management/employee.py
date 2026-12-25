
employees = []


def add_employee():
    print("\n--- Add Employee ---")

    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    designation = input("Enter Designation: ")
    department = input("Enter Department: ")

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
    emp_id = input("Enter Employee ID to search: ")

    for emp in employees:
        if emp["id"] == emp_id:
            print("Employee found:", emp)
            return

    print("Employee not found.")
