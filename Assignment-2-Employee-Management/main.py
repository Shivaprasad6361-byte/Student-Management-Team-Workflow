
from employee import add_employee, display_employees, search_employee
from department import add_department, display_departments
from salary import calculate_salary


def main():
    print("=" * 40)
    print("     EMPLOYEE MANAGEMENT SYSTEM")
    print("=" * 40)

    while True:
        print("\n1. Add Employee")
        print("2. Display Employees")
        print("3. Search Employee")
        print("4. Add Department")
        print("5. Display Departments")
        print("6. Calculate Salary")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_employee()

        elif choice == "2":
            display_employees()

        elif choice == "3":
            search_employee()

        elif choice == "4":
            add_department()

        elif choice == "5":
            display_departments()

        elif choice == "6":
            calculate_salary()

        elif choice == "7":
            print("Thank you for using Employee Management System!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
