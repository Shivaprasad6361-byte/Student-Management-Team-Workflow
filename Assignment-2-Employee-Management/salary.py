
def calculate_salary():
    print("\n--- Salary Calculation ---")

    employee_name = input("Enter Employee Name: ")
    basic_salary = float(input("Enter Basic Salary: "))
    bonus = float(input("Enter Bonus: "))
    deductions = float(input("Enter Deductions: "))

    net_salary = basic_salary + bonus - deductions

    print("\n--- Salary Details ---")
    print("Employee Name:", employee_name)
    print("Basic Salary:", basic_salary)
    print("Bonus:", bonus)
    print("Deductions:", deductions)
    print("Net Salary:", net_salary)
